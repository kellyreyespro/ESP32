const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
let source=fs.readFileSync(path.join(__dirname,'studio-1.js'),'utf8');source=source.slice(0,source.indexOf('function compile()'));
let ctx={location:{protocol:'http:',hostname:'4.3.2.1',origin:'http://4.3.2.1'},console};vm.createContext(ctx);vm.runInContext(source+`;C=normalizeConfig({total:150,visible:150,placement:'head',cap:5});S.pixels=blank();`,ctx);
let types=vm.runInContext('Object.keys(types)',ctx),cases=[];
for(let type of types)for(let reverse of [false,true])for(let f of [0,.137,.5,.9,1]){let step={type,unit:reverse?'led':'layer',from:reverse?147:1,to:reverse?4:43,time:5,color:'#da402b',color2:'#1278ca',width:23,cycles:3,level:78};if(type==='snapshot')step.frame=Array.from({length:150},(_,i)=>i%2?'#1266ff':'#20db60');ctx.input=step;ctx.f=f;let frame=vm.runInContext('applyStep(blank(),normStep(input),f)',ctx);cases.push({scene:{name:'Vector original '+type,mode:'sequence',steps:[step],loop:false,bri:5},time:f*5,expected:frame})}
fs.writeFileSync(path.join(__dirname,'golden-vectors.json'),JSON.stringify(cases));console.log(cases.length+' vectores calculados con el algoritmo original de Studio');
