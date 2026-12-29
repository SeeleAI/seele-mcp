import test from 'node:test';
import assert from 'node:assert/strict';
import { preflight } from '../chatgpt/reviewer.mjs';

const sample = { token: 'mock:oauth', image: crypto.randomUUID(), video: crypto.randomUUID(), artifacts: 2 };
function mock(trail, calls) {
  return async (url, options) => {
    assert.equal(url, 'https://test-openapi.seeles.ai/mcp/chatgpt');
    assert.equal(options.redirect, 'error');
    const { id, method, params: { name, arguments: args } } = JSON.parse(options.body);
    calls.push(name ?? method);
    if (method === 'tools/list') {
      const tools = ['get_project', 'get_generation', 'list_projects', 'stop_project'].map(name => ({
        name, annotations: { readOnlyHint: name !== 'stop_project', destructiveHint: name === 'stop_project' },
      }));
      return Response.json({ id, result: { tools } });
    }
    const projects = ['River Demo', 'Forest Adventure', 'Space Runner', 'Trail Demo']
      .map((name, i) => ({ name, project_id: String(i) }));
    const structuredContent = {
      list_projects: { projects },
      get_project: { ...args, summary: 'Done', artifact_count: 2, status: ['finished', 'finished', 'failed', trail][args.project_id] },
      get_generation: { ...args, status: 'completed' },
    }[name];
    return new Response('data: ' + JSON.stringify({ id, result: { structuredContent } }) + '\n\n');
  };
}
test('inspects fixtures via read tools only', async () => {
  const calls = [];
  await preflight(sample, '--test', mock('processing', calls));
  assert.deepEqual(calls, ['tools/list', 'list_projects', ...Array(4).fill('get_project'), 'get_generation', 'get_generation']);
});
test('fails closed for stale tasks, wrong counts and missing environment', async () => {
  await assert.rejects(preflight(sample, '--test', mock('finished', [])), /Trail Demo/);
  await assert.rejects(preflight({ ...sample, artifacts: 3 }, '--test', mock('processing', [])), /River/);
  await assert.rejects(preflight(sample, undefined, mock('processing', [])), /Select/);
});
