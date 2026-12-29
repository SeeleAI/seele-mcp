// Operator-only preflight. No account writes, refresh, stop requests or raw response logs.
import { pathToFileURL } from 'node:url';
import { stdin } from 'node:process';
import { text } from 'node:stream/consumers';

function check(ok, message) {
  if (!ok) throw new Error(message);
}

export async function preflight({ token, video, image, artifacts }, target, send = fetch) {
  check(['--test', '--production'].includes(target), 'Select --test or --production.');
  check(typeof token === 'string' && token.includes(':') && !/\s/.test(token), 'Use a reviewer OAuth access token.');
  check(Number.isSafeInteger(artifacts) && artifacts >= 0, 'Supply the known River artifact count.');
  const uuid = /^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$/i;
  check(uuid.test(video) && uuid.test(image) && video.toLowerCase() !== image.toLowerCase(), 'Supply two distinct media UUIDs.');
  const host = target === '--test' ? 'test-openapi.seeles.ai' : 'openapi.seeles.ai';
  let id = 0;
  async function rpc(method, params = {}) {
    const response = await send('https://' + host + '/mcp/chatgpt', {
      method: 'POST', redirect: 'error', signal: AbortSignal.timeout(15000),
      headers: {
        authorization: 'Bearer ' + token, 'content-type': 'application/json',
        accept: 'application/json, text/event-stream', 'mcp-protocol-version': '2025-06-18',
      },
      body: JSON.stringify({ jsonrpc: '2.0', id: ++id, method, params }),
    });
    check(response.ok, 'MCP returned HTTP ' + response.status);
    const body = await response.text();
    const events = body.split(/\r?\n/).filter(line => line.startsWith('data:'));
    const reply = events.length
      ? events.map(line => JSON.parse(line.slice(5))).find(item => item.id === id)
      : JSON.parse(body);
    check(reply?.id === id && reply.result && !reply.result.isError, (params.name ?? method) + ' failed.');
    return reply.result;
  }
  const { tools } = await rpc('tools/list');
  check(tools.map(t => t.name).sort().join() === 'get_generation,get_project,list_projects,stop_project',
    'Expected the four production directory tools.');
  for (const tool of tools) {
    const stop = tool.name === 'stop_project';
    check(tool.annotations?.readOnlyHint === !stop && tool.annotations.destructiveHint === stop,
      'Check tool permissions.');
  }
  const read = async (name, args) => (await rpc('tools/call', { name, arguments: args })).structuredContent;
  const { projects } = await read('list_projects', { page: 1, page_size: 5 });
  for (const name of ['River Demo', 'Forest Adventure', 'Space Runner', 'Trail Demo']) {
    const matches = projects.filter(p => p.name === name);
    check(matches.length === 1, 'Expected one ' + name + ' in the first five projects.');
    const project_id = matches[0].project_id;
    const job = await read('get_project', { project_id });
    const expected = { 'Trail Demo': 'processing', 'Space Runner': 'failed' }[name] ?? 'finished';
    check(job.project_id === project_id && job.status === expected, name + ' must be ' + expected + '.');
    if (name === 'River Demo') check(job.summary?.trim() && job.artifact_count === artifacts, 'Check River summary and count.');
  }
  for (const generation_id of [image, video]) {
    const media = await read('get_generation', { generation_id });
    check(media.generation_id === generation_id && media.status === 'completed' &&
      Object.keys(media).every(k => ['generation_id', 'status', 'next_check_seconds'].includes(k)),
      'Check sample media status and data minimization.');
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  try {
    check(!stdin.isTTY, 'Pipe private JSON from a secret manager.');
    await preflight(JSON.parse(await text(stdin)), process.argv[2]);
    console.log('Reviewer preflight passed. Recheck Trail Demo before cancellation.');
  } catch (error) {
    console.error(error.constructor === Error ? error.message : 'Check input, network and MCP response format.');
    process.exitCode = 1;
  }
}
