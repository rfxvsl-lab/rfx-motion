#!/usr/bin/env node
const fs=require('fs'),path=require('path'),os=require('os');
const root=path.join(__dirname,'..','skills');
// setiap folder di skills/ yang punya SKILL.md ikut terpasang
const skills=fs.readdirSync(root).filter(s=>fs.existsSync(path.join(root,s,'SKILL.md')));
const targets={
  codex:path.join(os.homedir(),'.codex','skills'),
  claude:path.join(os.homedir(),'.claude','skills'),
  agents:path.join(os.homedir(),'.agents','skills'),
  cursor:path.join(os.homedir(),'.cursor','skills'),
};
const arg=(process.argv[2]||'all').toLowerCase();
const list=arg==='all'?Object.keys(targets):[arg];
for(const name of list){
  if(!targets[name]){console.error('Unknown target:',name);process.exit(1);}
  for(const skill of skills){
    const dest=path.join(targets[name],skill);
    fs.rmSync(dest,{recursive:true,force:true}); // buang versi lama supaya file yang sudah dihapus tidak tertinggal
    fs.mkdirSync(dest,{recursive:true});
    fs.cpSync(path.join(root,skill),dest,{recursive:true});
    console.log('Installed',skill,'->',dest);
  }
}
for(const s of skills) console.log(`Use in your agent: $${s} / @${s} / /${s}`);
