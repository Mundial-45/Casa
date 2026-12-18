using System;
using System.IO;
using System.Reflection;
using System.Diagnostics;
using System.Windows.Forms;
[assembly: AssemblyTitle("Mi Reforma Ver-2")]
[assembly: AssemblyProduct("Mi Reforma Ver-2")]
[assembly: AssemblyVersion("2.11.0.0")]
[assembly: AssemblyFileVersion("2.11.0.0")]

internal static class MiReforma {
    static string Edge() {
        foreach (var folder in new[]{Environment.SpecialFolder.ProgramFilesX86,Environment.SpecialFolder.ProgramFiles,Environment.SpecialFolder.LocalApplicationData}) {
            string root=Environment.GetFolderPath(folder);
            if (String.IsNullOrEmpty(root)) continue;
            string file=Path.Combine(root,@"Microsoft\Edge\Application\msedge.exe");
            if (File.Exists(file)) return file;
        }
        throw new FileNotFoundException("No se encontró Microsoft Edge. Instálalo para abrir Mi Reforma Ver-2.");
    }
    static void Extract(string dir) {
        Directory.CreateDirectory(dir);
        foreach (string file in new[]{"manifest.json","icon-192.png","icon-512.png","index.html"}) {
            string path=Path.Combine(dir,file), temp=path+"."+Guid.NewGuid().ToString("N")+".tmp";
            try {
                using (Stream src=Assembly.GetExecutingAssembly().GetManifestResourceStream(file))
                using (Stream dst=File.Open(temp,FileMode.CreateNew,FileAccess.Write,FileShare.None)) src.CopyTo(dst);
                if (File.Exists(path)) File.Replace(temp,path,null);
                else File.Move(temp,path);
            } finally { if (File.Exists(temp)) File.Delete(temp); }
        }
    }
    [STAThread]
    static int Main(string[] args) {
        bool visual=args.Length==1 && args[0]=="--prueba-visual";
        bool test=args.Length==1 && args[0]=="--comprobar";
        try {
            string edge=Edge();
            string dir=visual ? Path.Combine(Path.GetTempPath(),"MiReforma-"+Guid.NewGuid().ToString("N")) : test ? Path.Combine(Environment.CurrentDirectory,"prueba-ver2") :
                Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),"MiReforma-Ver-2");
            Extract(dir);
            // Entrada local opcional. El proyecto no se compila ni se publica con el programa.
            string incoming=Path.Combine(dir,"proyecto-pendiente.json");
            if (File.Exists(incoming) && new FileInfo(incoming).Length<=3000000) {
                string encoded=Convert.ToBase64String(File.ReadAllBytes(incoming));
                string html=Path.Combine(dir,"index.html");
                string page=File.ReadAllText(html);
                int pos=page.IndexOf("</head>",StringComparison.OrdinalIgnoreCase);
                if (pos>=0) File.WriteAllText(html,page.Insert(pos,"<meta name=\"proyecto-local\" content=\""+encoded+"\">"),new System.Text.UTF8Encoding(false));
            }
            if (test) return 0;
            string url=new Uri(Path.Combine(dir,"index.html")).AbsoluteUri;
            string profile=Path.Combine(dir,"perfil");
            var start=new ProcessStartInfo(edge,"--app=\""+url+"\" --user-data-dir=\""+profile+"\" --start-maximized --no-first-run --no-default-browser-check");
            start.UseShellExecute=false;
            Process.Start(start);
            return 0;
        } catch (Exception e) {
            if (!test) MessageBox.Show("No se pudo abrir Mi Reforma Ver-2.\n"+e.Message,"Mi Reforma Ver-2",MessageBoxButtons.OK,MessageBoxIcon.Error);
            return 1;
        }
    }
}
