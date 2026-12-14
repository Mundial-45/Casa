"""Compilar desde Windows con Python 3 y el compilador de .NET Framework."""
from pathlib import Path
import tempfile, os, struct, subprocess, sys
root=Path(__file__).resolve().parents[1]
folder=Path(sys.argv[1] if len(sys.argv)>1 else 'dist').resolve()
folder.mkdir(exist_ok=True,parents=True)
target=folder/'MiReforma Ver-2.exe'
if target.exists():
    raise SystemExit('Ya existe el EXE. Elige otra carpeta para conservarlo.')
csc=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
if not csc.exists():
    csc=Path(os.environ['WINDIR'])/'Microsoft.NET/Framework/v4.0.30319/csc.exe'
with tempfile.TemporaryDirectory() as tmp:
    build=Path(tmp)
    png=(root/'icon-192.png').read_bytes()
    w,h=struct.unpack('>II',png[16:24])
    icon=build/'casa.ico'
    icon.write_bytes(struct.pack('<HHHBBBBHHII',0,1,1,w,h,0,0,1,32,len(png),22)+png)
    binary=build/'MiReforma.exe'
    args=[str(csc),'/nologo','/target:winexe','/platform:anycpu','/optimize+','/codepage:65001',
          '/reference:System.Windows.Forms.dll','/win32icon:'+str(icon),'/out:'+str(binary)]
    for name in ['index.html','manifest.json','icon-192.png','icon-512.png']:
        args.append('/resource:'+str(root/name)+','+name)
    subprocess.run(args+[str(root/'windows/MiReforma.cs')],check=True)
    subprocess.run([str(binary),'--comprobar'],cwd=build,check=True)
    for name in ['index.html','manifest.json','icon-192.png','icon-512.png']:
        if (build/'prueba-ver2'/name).read_bytes()!=(root/name).read_bytes():
            raise SystemExit('Ha fallado la verificación de '+name)
    with target.open('xb') as stream:
        stream.write(binary.read_bytes())
print(target)
