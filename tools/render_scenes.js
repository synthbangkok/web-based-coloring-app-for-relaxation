// Usage: node render_scenes.js WORKDIR [id ...]   Writes <id>.color.png and <id>.lines.png for build_scenes.py
const {chromium}=require('playwright'),{S,W,H,svg}=require('./scenes.js');
(async()=>{const [dir,...ids]=process.argv.slice(2),br=await chromium.launch(),pg=await br.newPage({viewport:{width:W,height:H}});
for(const id of ids.length?ids:Object.keys(S))for(const m of ['color','lines']){
  // 'lines' paints every fill white, so only visible outlines remain
  const s=m==='lines'?svg(id,m).replace(/fill="#(?!000)[0-9a-f]{6}"/g,'fill="#ffffff"').replace(/fill="#fff"/g,'fill="#ffffff"'):svg(id,m);
  await pg.setContent(`<style>body{margin:0}svg{display:block}</style>${s}`);await pg.screenshot({path:`${dir}/${id}.${m}.png`})}
await br.close()})();
