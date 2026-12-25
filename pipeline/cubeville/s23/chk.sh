cd "$(dirname "$0")"; bash build.sh; python3 - <<'P'
s=open('anim.html').read(); i=s.rindex('<script>')+8; b=s[i:s.index('</script>',i)]
o='\n'.join(open(f).read() for f in ['lib.js','../world.js','../avatar.js','../world2.js','../world3.js','../world4.js'])
open('/tmp/chk23.js','w').write(o+'\n'+b)
P
node --check /tmp/chk23.js 2>&1 | head -5 | cut -c1-300
