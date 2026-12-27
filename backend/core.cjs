(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.ForgeCore=api;})(globalThis,function(){
const DIR={up:[0,-1],down:[0,1],left:[-1,0],right:[1,0]},actions=['up','right','down','left','swap'],key=(x,z)=>`${x},${z}`;
function footprint(b){return b.o==='X'?[[b.x,b.z],[b.x+1,b.z]]:b.o==='Z'?[[b.x,b.z],[b.x,b.z+1]]:[[b.x,b.z]];}
function roll(b,d){let [dx,dz]=DIR[d],{x,z,o}=b;if(o==='U')return dx?{x:x+(dx<0?-2:1),z,o:'X'}:{x,z:z+(dz<0?-2:1),o:'Z'};if(o==='X'&&dx)return{x:x+(dx<0?-1:2),z,o:'U'};if(o==='Z'&&dz)return{x,z:z+(dz<0?-1:2),o:'U'};return{x:x+dx,z:z+dz,o};}
function prepare(l){if(!l.map)l.map=Object.fromEntries(l.tiles.map(t=>[key(t.x,t.z),t]));return l;}
function initial(l){return{b:{...l.start},mask:l.initialMask||0,used:false,split:null,active:0};}
function cells(s){return s.split?s.split.map(c=>[c.x,c.z]):footprint(s.b);}
function stateKey(s){return s.split?`S:${s.split.map(c=>key(c.x,c.z)).join(';')}:${s.active}:${s.mask}:${+s.used}`:`${s.b.x},${s.b.z},${s.b.o}:${s.mask}:${+s.used}`;}
function step(l,s,a){prepare(l);if(a==='swap'){if(!s.split)return null;return{state:{...s,active:1-s.active},events:['swap']};}if(!DIR[a])return null;let n={...s,b:s.b&&{...s.b},split:s.split&&s.split.map(c=>({...c}))},events=[];let old=new Set(cells(s).map(c=>key(...c)));if(n.split){let c=n.split[n.active],d=DIR[a];c.x+=d[0];c.z+=d[1];let q=n.split[1-n.active];if(c.x===q.x&&c.z===q.z)return null;}else n.b=roll(n.b,a);
function check(){for(const [x,z] of cells(n)){const t=l.map[key(x,z)];if(!t||(t.type==='bridge'&&!(n.mask&(1<<t.group))))return 'fall';if(t.type==='fragile'&&!n.split&&n.b.o==='U')return 'break';}return null;}
let fail=check();if(fail)return{state:n,fail,events};
for(const [x,z] of cells(n)){const t=l.map[key(x,z)];if(t.type==='soft'||t.type==='heavy'){if(t.type==='heavy'&&(n.split||n.b.o!=='U'))continue;let was=old.has(key(x,z));if(was&&!(t.type==='heavy'&&!s.split&&s.b.o!=='U'))continue;let before=n.mask;n.mask=t.mode==='toggle'?n.mask^(1<<t.group):n.mask|(1<<t.group);if(before!==n.mask)events.push((n.mask&(1<<t.group))?'bridge_open':'bridge_close',t.type==='soft'?'switch_soft':'switch_heavy');}}
fail=check();if(fail)return{state:n,fail,events};
if(!n.split&&n.b.o==='U'){let t=l.map[key(n.b.x,n.b.z)];if(t.type==='splitter'&&!n.used){n.used=true;n.split=t.spawn.map(c=>({...c}));n.active=0;n.b=null;events.push('split');fail=check();if(fail)return{state:n,fail,events};}}
if(n.split){const [a,b]=n.split;if(Math.abs(a.x-b.x)+Math.abs(a.z-b.z)===1){n.b={x:Math.min(a.x,b.x),z:Math.min(a.z,b.z),o:a.x!==b.x?'X':'Z'};n.split=null;n.active=0;events.push('merge');}}
let won=!n.split&&n.b.o==='U'&&n.b.x===l.goal.x&&n.b.z===l.goal.z;return{state:n,won,events};}
function solve(l,limit=250000,start){prepare(l);let s=start||initial(l),k=stateKey(s),q=[s],parents=new Map([[k,null]]);for(let i=0;i<q.length&&i<limit;i++){let c=q[i],ck=stateKey(c);for(let a of actions){let r=step(l,c,a);if(!r||r.fail)continue;let nk=stateKey(r.state);if(parents.has(nk))continue;parents.set(nk,[ck,a]);if(r.won){let path=[];for(let p=nk;parents.get(p);){let [prev,act]=parents.get(p);path.push(act);p=prev;}return path.reverse();}q.push(r.state);}}return null;}
return{DIR,actions,key,footprint,roll,prepare,initial,cells,stateKey,step,solve};});
