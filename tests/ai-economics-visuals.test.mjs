import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
test('paired AI economics articles retain safe percentage ranges and readable figures', () => {
  for (const [path,lang] of [['src/content/posts/ai/ai-agent-unit-economics.mdx','ko'],['src/content/posts/en/ai/ai-agent-unit-economics.mdx','en']]) {
    const source=readFileSync(path,'utf8');
    assert.doesNotMatch(source,/20~25%|70~75%/);
    for (const variant of ['funnel','cost','example','counterfactual'])
      assert.ok(source.includes(`<AgentEconomicsFigures variant="${variant}" language="${lang}" />`),path+' '+variant);
    assert.match(source,/draft: false/);
  }
  const ko=readFileSync('src/content/posts/ai/ai-agent-unit-economics.mdx','utf8');
  assert.match(ko,/20–25%/);
  assert.match(ko,/70–75%/);
});
