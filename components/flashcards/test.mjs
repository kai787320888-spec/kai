import test from 'node:test'
import assert from 'node:assert/strict'
import {preview, review, Rating, retrievability} from './src/srs.ts'
import {parseClozeTemplate, revealClozes} from './src/cloze-parser.service.ts'
import {applyStreakGrace} from './src/streak.ts'
import {getMatchGameXp} from './src/xp-rules.ts'
import {region, masks} from './src/occlusion.ts'

const now = Date.parse('2026-12-19T12:00:00+08:00')
test('four grades and intervals', () => {
  const p = preview(undefined,now)
  assert.equal(Object.keys(p).length,4)
  assert.ok(p[Rating.Easy] > p[Rating.Again])
})
test('save, reload and review', () => {
  const a = JSON.parse(JSON.stringify(review(undefined,Rating.Good,now)))
  const b = review(a,Rating.Again,a.due)
  assert.equal(b.reps,2)
  assert.equal(b.seen,now)
  assert.ok(b.due > a.due)
  assert.ok(retrievability(a,a.due) <= 1)
})
test('grouped Chinese blanks with hints', () => {
  const s = '{{c1::床前}}明月光，{{c2::疑是::动词}}地上{{c1::霜}}'
  const cards = parseClozeTemplate(s)
  assert.equal(cards.length,2)
  assert.ok(!cards[0].question.includes('床前'))
  assert.equal(revealClozes(s),'床前明月光，疑是地上霜')
})
test('duplicate days and grace', () => {
  const logs = [1,1,2].map(d=>({reviewDate:new Date(now-d*86400000).toISOString()}))
  assert.deepEqual(applyStreakGrace(logs,new Date(now)),{streak:2,graceUsed:true})
})
test('match bonus', () => assert.equal(getMatchGameXp({isPerfect:true,elapsedSeconds:50}),75))
const image = {x:10,y:10,width:100,height:100}
const a = region('a',{x:60,y:60,width:-70,height:-50},image)
const b = region('b',{x:60,y:60,width:90,height:90},image)
test('clip reverse drag and selectively reveal', () => {
  assert.deepEqual(a,{id:'a',x:0,y:0,width:0.5,height:0.5})
  assert.deepEqual(masks([a,b],'a',true),[b])
  assert.deepEqual(masks([a,b],'a',false,false),[a])
})
test('reject duplicate or empty regions', () => {
  assert.throws(()=>masks([a,a],'a'))
  assert.throws(()=>region('c',{...image,width:0},image))
})
