// Compiled in memory by PowerShell 7; no external SDK or runtime installation.
using System;
using System.IO;
using System.IO.Compression;
using System.Linq;
using System.Collections.Generic;
using System.Text;
using System.Text.Json;
using System.Text.RegularExpressions;
using System.Xml.Linq;
public static class ExamNative {
 static readonly XNamespace W="http://schemas.openxmlformats.org/wordprocessingml/2006/main", M="http://schemas.openxmlformats.org/officeDocument/2006/math", R="http://schemas.openxmlformats.org/officeDocument/2006/relationships", P="http://schemas.openxmlformats.org/package/2006/relationships", C="http://schemas.openxmlformats.org/package/2006/content-types";
 static JsonElement cfg;
 public static void Configure(string path){cfg=JsonDocument.Parse(File.ReadAllText(path)).RootElement.Clone();}
 static string S(string k,string s=null)=>s==null?cfg.GetProperty(k).GetString():cfg.GetProperty(k).GetProperty(s).GetString();
 static double N(string k,string s)=>cfg.GetProperty(k).GetProperty(s).GetDouble();
 static int Tw(double v)=>(int)Math.Round(v*20);
 static int Cm(double v)=>(int)Math.Round(v/2.54*1440);
 static int Mm(double v)=>(int)Math.Round(v/25.4*1440);
 static int Size(string r)=>(int)(2*(cfg.GetProperty("sizes_pt").TryGetProperty(r,out var size)?size.GetDouble():N("sizes_pt","body")));
 static XElement E(string n,params object[] a)=>new XElement(W+n,a);
 static XAttribute A(string n,object v)=>new XAttribute(W+n,v);
 static XElement V(string n,object v)=>E(n,A("val",v));
 static XElement Get(XElement x,string n,bool first=false){var y=x.Element(W+n);if(y==null){y=E(n);if(first)x.AddFirst(y);else x.Add(y);}return y;}
 static XElement Set(XElement x,string n,params object[] a){var y=Get(x,n);y.RemoveAttributes();y.Add(a);return y;}
 static void Remove(XElement x,params string[] names){foreach(var n in names)x.Elements(W+n).Remove();}
 static string Text(XElement x)=>String.Concat(x.Descendants(W+"t").Select(t=>t.Value));
 static bool Title(string s)=>Regex.IsMatch(s.Trim(),@"^LỜI GIẢI(?:\s*[-–—]\s*|\s+)(?:ĐỀ\b|\d)",RegexOptions.IgnoreCase);
 static bool Heading(string r)=>new[]{"subject","exam_code","solution_title","section","question","subheading"}.Contains(r);
 static bool Bold(XElement p){var r=p.Descendants(W+"r").Where(x=>Text(x).Trim()!="").ToList();return r.Count>0&&r.All(x=>x.Element(W+"rPr")?.Element(W+"b")!=null&&(string)x.Element(W+"rPr").Element(W+"b").Attribute(W+"val")!="0");}
 static Dictionary<string,byte[]> Read(string path){var d=new Dictionary<string,byte[]>();using(var z=ZipFile.OpenRead(path))foreach(var e in z.Entries){using(var f=e.Open())using(var b=new MemoryStream()){f.CopyTo(b);d.Add(e.FullName,b.ToArray());}}return d;}
 static XDocument Xml(Dictionary<string,byte[]> d,string n)=>XDocument.Parse(Encoding.UTF8.GetString(d[n]).TrimStart('\uFEFF'));
 static void Put(Dictionary<string,byte[]> d,string n,XDocument x)=>d[n]=Encoding.UTF8.GetBytes(x.ToString(SaveOptions.DisableFormatting));
 static void Put(Dictionary<string,byte[]> d,string n,XElement x)=>Put(d,n,new XDocument(x));
 public static string Output(string path,bool force,params string[] sources){
  path=Path.GetFullPath(path);if(path.Split(Path.DirectorySeparatorChar,Path.AltDirectorySeparatorChar).Any(x=>x.Equals("original",StringComparison.OrdinalIgnoreCase)))throw new IOException("Cannot write into original/");
  if(sources.Any(s=>Path.GetFullPath(s).Equals(path,StringComparison.OrdinalIgnoreCase)))throw new IOException("Output must differ from source");
  if(File.Exists(path)&&!force)throw new IOException("Output exists; use -Force");return path;
 }
 static void Save(Dictionary<string,byte[]> d,string path,bool force,params string[] sources){
  path=Output(path,force,sources);Directory.CreateDirectory(Path.GetDirectoryName(path));string tmp=Path.Combine(Path.GetDirectoryName(path),Guid.NewGuid()+".tmp");
  try{using(var z=ZipFile.Open(tmp,ZipArchiveMode.Create))foreach(var kv in d){using(var f=z.CreateEntry(kv.Key).Open())f.Write(kv.Value,0,kv.Value.Length);}using(var z=ZipFile.OpenRead(tmp)){foreach(var e in z.Entries)using(var f=e.Open())f.CopyTo(Stream.Null);}File.Move(tmp,path,force);}finally{if(File.Exists(tmp))File.Delete(tmp);}
 }
 static void RunStyle(XElement rp,string role,bool? bold=null,bool math=false){
  if(!math){Set(rp,"rFonts",A("ascii",S("font_family")),A("hAnsi",S("font_family")),A("eastAsia",S("font_family")),A("cs",S("font_family")));Set(rp,"spacing",A("val",Tw(N("character","spacing_pt"))));Set(rp,"w",A("val",N("character","scale_percent")));}
  Set(rp,"sz",A("val",Size(role)));Set(rp,"szCs",A("val",Size(role)));Set(rp,"color",A("val",S("font_color")));if(bold.HasValue){Set(rp,"b",A("val",bold.Value?1:0));Set(rp,"bCs",A("val",bold.Value?1:0));}
 }
 static XElement Run(string t,bool b=false,bool it=false){var r=E("r");if(b||it)r.Add(E("rPr",b?E("b"):null,it?E("i"):null));foreach(var s in Regex.Split(t,"(\t|\n)")){if(s=="\t")r.Add(E("tab"));else if(s=="\n")r.Add(E("br"));else if(s!="")r.Add(E("t",new XAttribute(XNamespace.Xml+"space","preserve"),s));}return r;}
 static XElement Para(string t,bool bold=false){var p=E("p");var a=Regex.Split(t,@"(\*\*(?!\s)[^*]+?(?<!\s)\*\*|(?<!\*)\*(?![\s*])[^*]+?(?<!\s)\*(?!\*)|`[^`]+`)");for(int i=0;i<a.Length;i++){string s=a[i];if(s=="")continue;bool b=i%2==1&&s.StartsWith("**"),it=i%2==1&&!b&&s.StartsWith("*"),code=i%2==1&&s.StartsWith("`");p.Add(Run(b?s.Substring(2,s.Length-4):it||code?s.Substring(1,s.Length-2):s,bold||b,it));}return p;}
 static XElement Override(string n,string kind)=>new XElement(C+"Override",new XAttribute("PartName","/word/"+n+".xml"),new XAttribute("ContentType","application/vnd.openxmlformats-officedocument.wordprocessingml."+kind+"+xml"));
 static XElement Rel(string id,string kind,string target)=>new XElement(P+"Relationship",new XAttribute("Id",id),new XAttribute("Type",R.NamespaceName+"/"+kind),new XAttribute("Target",target));
 static string Part(Dictionary<string,byte[]> d,string name,string kind,XElement root){
  var rel=Xml(d,"word/_rels/document.xml.rels");var ct=Xml(d,"[Content_Types].xml");string target=name+".xml";
  var old=rel.Root.Elements().FirstOrDefault(e=>(string)e.Attribute("Target")==target&&(string)e.Attribute("Type")==R.NamespaceName+"/"+kind);
  string id=old==null?"rIdNative"+name.Replace("-",""):(string)old.Attribute("Id");
  if(old==null){if(rel.Root.Elements().Any(e=>(string)e.Attribute("Id")==id))throw new IOException("Relationship collision");rel.Root.Add(Rel(id,kind,target));}
  if(!ct.Root.Elements().Any(e=>(string)e.Attribute("PartName")=="/word/"+target))ct.Root.Add(Override(name,kind));
  Put(d,"word/_rels/document.xml.rels",rel);Put(d,"[Content_Types].xml",ct);Put(d,"word/"+target,root);return id;
 }
 static Dictionary<string,byte[]> Package(IEnumerable<XElement> blocks){
  var d=new Dictionary<string,byte[]>();
  Put(d,"[Content_Types].xml",new XElement(C+"Types",new XElement(C+"Default",new XAttribute("Extension","rels"),new XAttribute("ContentType","application/vnd.openxmlformats-package.relationships+xml")),new XElement(C+"Default",new XAttribute("Extension","xml"),new XAttribute("ContentType","application/xml")),Override("document","document.main"),Override("styles","styles"),Override("settings","settings")));
  Put(d,"_rels/.rels",new XElement(P+"Relationships",Rel("rId1","officeDocument","word/document.xml")));
  Put(d,"word/_rels/document.xml.rels",new XElement(P+"Relationships",Rel("rIdStyles","styles","styles.xml"),Rel("rIdSettings","settings","settings.xml")));
  Put(d,"word/document.xml",new XElement(W+"document",new XAttribute(XNamespace.Xmlns+"w",W),new XAttribute(XNamespace.Xmlns+"m",M),new XAttribute(XNamespace.Xmlns+"r",R),E("body",blocks,E("sectPr"))));
  Put(d,"word/styles.xml",E("styles",E("style",A("type","paragraph"),A("styleId","Normal"),A("default",1),V("name","Normal"))));
  Put(d,"word/settings.xml",E("settings",E("compat",E("compatSetting",A("name","compatibilityMode"),A("uri","http://schemas.microsoft.com/office/word"),A("val",15)))));return d;
 }
 // Restricted display TeX grammar. Unrecognized syntax is rejected, not flattened.
 class MathParser {
  string s;int i;public MathParser(string t){s=t;}
  XElement MR(string t,bool roman=false)=>new XElement(M+"r",roman?new XElement(M+"rPr",new XElement(M+"sty",new XAttribute(M+"val","p"))):null,new XElement(M+"t",new XAttribute(XNamespace.Xml+"space","preserve"),t));
  List<XElement> Group(bool roman=false){if(i>=s.Length||s[i++]!='{')throw new FormatException("Expected math group");var r=Seq('}',roman);if(i>=s.Length||s[i++]!='}')throw new FormatException("Unclosed math group");return r;}
  List<XElement> Atom(bool roman=false,bool groupDigits=false){
   if(i>=s.Length)throw new FormatException("Missing math atom");char c=s[i++];if(c=='{'){i--;return Group(roman);}
   if(c=='('||c=='['){char stop=c=='('?')':']';var inner=Seq(stop,roman);if(i>=s.Length||s[i++]!=stop)throw new FormatException("Unclosed math delimiter");return new List<XElement>{new XElement(M+"d",new XElement(M+"dPr",new XElement(M+"begChr",new XAttribute(M+"val",c)),new XElement(M+"endChr",new XAttribute(M+"val",stop)),new XElement(M+"sepChr",new XAttribute(M+"val","")),new XElement(M+"grow")),new XElement(M+"e",inner))};}
   if(c=='\\'){
    int k=i;while(i<s.Length&&Char.IsLetter(s[i]))i++;string cmd=s.Substring(k,i-k);
    if(cmd==""){if(i>=s.Length)throw new FormatException("Trailing escape");char a=s[i++];if(a==' ')return new List<XElement>{MR("\u2005")};if("%,{}_$#&".Contains(a))return new List<XElement>{MR(a.ToString(),true)};throw new FormatException("Unknown escape "+a);}
    if(cmd=="frac"){var num=Group(roman);return new List<XElement>{new XElement(M+"f",new XElement(M+"fPr",new XElement(M+"type",new XAttribute(M+"val","bar"))),new XElement(M+"num",num),new XElement(M+"den",Group(roman)))};}
    if(cmd=="mathrm"||cmd=="text")return Group(true);
    if(cmd=="sqrt")return new List<XElement>{new XElement(M+"rad",new XElement(M+"radPr",new XElement(M+"degHide",new XAttribute(M+"val","1"))),new XElement(M+"deg"),new XElement(M+"e",Group(roman)))};
    var map=new Dictionary<string,string>{{"times","×"},{"approx","≈"},{"cdot","·"},{"pm","±"},{"le","≤"},{"ge","≥"},{"neq","≠"},{"quad"," "},{"qquad","  "},{"alpha","α"},{"beta","β"}};
    if(map.ContainsKey(cmd))return new List<XElement>{MR(map[cmd],roman||!new[]{"alpha","beta"}.Contains(cmd))};throw new FormatException("Unsupported TeX command: "+cmd);
   }
   if(c=='}'||c==')'||c==']'||c=='^'||c=='_')throw new FormatException("Unexpected math token "+c);
   string val=c=='-'?"−":c.ToString();
   if(groupDigits&&Char.IsDigit(c)){while(i<s.Length&&Char.IsDigit(s[i]))val+=s[i++];}
   return new List<XElement>{MR(val,roman||(!Char.IsLetterOrDigit(c)))};
  }
  List<XElement> Seq(char stop='\0',bool roman=false){
   var result=new List<XElement>();while(i<s.Length&&s[i]!=stop){if(Char.IsWhiteSpace(s[i])){i++;continue;}var atom=Atom(roman,true);List<XElement> sub=null,sup=null;
    while(i<s.Length&&(s[i]=='_'||s[i]=='^')){char op=s[i++];var arg=Atom(roman);if(op=='_'){if(sub!=null)throw new FormatException("Duplicate subscript");sub=arg;}else{if(sup!=null)throw new FormatException("Duplicate superscript");sup=arg;}}
    if(sub!=null&&sup!=null)result.Add(new XElement(M+"sSubSup",new XElement(M+"e",atom),new XElement(M+"sub",sub),new XElement(M+"sup",sup)));
    else if(sub!=null)result.Add(new XElement(M+"sSub",new XElement(M+"e",atom),new XElement(M+"sub",sub)));
    else if(sup!=null)result.Add(new XElement(M+"sSup",new XElement(M+"e",atom),new XElement(M+"sup",sup)));
    else result.AddRange(atom);
   }return result;
  }
  public XElement Parse(){var r=Seq();if(i!=s.Length)throw new FormatException("Unparsed math");return E("p",new XElement(M+"oMathPara",new XElement(M+"oMath",r)));}
 }
 static XElement Table(List<string[]> rows){
  if(rows.Count==0||rows[0].Length==0||rows.Any(r=>r.Length!=rows[0].Length))throw new FormatException("Invalid rectangular Markdown table");
  int width=(Mm(N("paper","width_mm"))-2*Cm(N("paper","margin_cm")))/rows[0].Length;
  return E("tbl",E("tblPr"),E("tblGrid",rows[0].Select(c=>E("gridCol",A("w",width)))),rows.Select(row=>E("tr",row.Select(cell=>E("tc",E("tcPr"),Para(cell))))));
 }
 static List<XElement> Markdown(string path,bool sol,string title=null){
  var lines=File.ReadAllLines(path);var result=new List<XElement>();bool first=true;
  if(!lines.Any(l=>!String.IsNullOrWhiteSpace(l)))throw new FormatException("Empty Markdown");
  if(title!=null)result.Add(Para(title,true));
  for(int i=0;i<lines.Length;i++){
   string line=lines[i].Trim();if(line==""||line=="---")continue;string plain=Regex.Replace(line,@"^#{1,6}\s+","");
   if(first&&sol){var legacy=Regex.Match(plain,@"^Đề\s+(\d+[.\d]*)$",RegexOptions.IgnoreCase);first=false;
    if(title!=null&&(Title(plain)||legacy.Success||plain.Equals("LỜI GIẢI",StringComparison.OrdinalIgnoreCase)))continue;
    if(title==null&&legacy.Success){result.Add(Para("LỜI GIẢI - ĐỀ SỐ "+legacy.Groups[1].Value,true));continue;}
   }first=false;
   if(line.Contains("!["))throw new FormatException("Transcribe source images; preserve existing illustrations via source DOCX");
   if(line.StartsWith("$$")&&line.EndsWith("$$")&&line.Length>4){result.Add(new MathParser(line.Substring(2,line.Length-4)).Parse());continue;}
   if(line.Contains("$$"))throw new FormatException("Display math must occupy one line");
   if(line.StartsWith("|")){var rows=new List<string[]>();int j=i;for(;j<lines.Length&&lines[j].TrimStart().StartsWith("|");j++){var cells=lines[j].Trim().Trim('|').Split('|').Select(c=>c.Trim()).ToArray();if(!cells.All(c=>Regex.IsMatch(c,@"^:?-{3,}:?$")))rows.Add(cells);}result.Add(Table(rows));i=j-1;continue;}
   if(line.StartsWith("```")||line.StartsWith("~~~"))throw new FormatException("Fenced code not supported in exam Markdown");
   result.Add(Para(plain,plain!=line));
  }return result;
 }
 class Mark {public string Fmt,Pattern;public int Start,Length;}
 static Mark Marker(XElement p){
  if(p.Descendants(W+"br").Any()||p.Descendants(W+"drawing").Any()||p.Descendants(M+"oMath").Any()||p.Descendants(W+"tab").Any(x=>!x.Ancestors(W+"pPr").Any()))return null;
  string t=Text(p);var b=Regex.Match(t,@"^([ \t]*)([-•+])\s+(?=\S)");if(b.Success)return new Mark{Fmt="bullet",Pattern=S("list","bullet_character"),Start=1,Length=b.Length};
  var m=Regex.Match(t,@"^\s*(\d{1,3}|[A-Za-z])([.)])(?:\s+|(?<=[.)])(?=[A-ZÀ-Ỹ]))(?=\S)");if(!m.Success)return null;
  string lab=m.Groups[1].Value;int n;bool digit=int.TryParse(lab,out n);if(!digit)n=Char.ToLowerInvariant(lab[0])-'a'+1;if(n<1||(digit&&n.ToString()!=lab))return null;
  return new Mark{Fmt=digit?"decimal":Char.IsUpper(lab[0])?"upperLetter":"lowerLetter",Pattern="%1"+m.Groups[2].Value,Start=n,Length=m.Length};
 }
 static string Role(XElement p,bool sol,out int split){
  split=0;string t=Text(p).Trim();if(p.Elements(M+"oMathPara").Any()||p.Elements(M+"oMath").Any())return "equation";if(p.Ancestors(W+"tc").Any())return "table";
  if(Regex.IsMatch(t,@"^MÔN THI\s*:",RegexOptions.IgnoreCase))return "subject";if(Regex.IsMatch(t,@"^ĐỀ SỐ\b",RegexOptions.IgnoreCase))return "exam_code";if(Title(t))return "solution_title";
  if(Regex.IsMatch(t,@"^(Chế độ tài khoản|Căn cứ|Ghi chú)\s*:",RegexOptions.IgnoreCase))return "note";if(Regex.IsMatch(t,@"^Phần\s+[IVX]+\b",RegexOptions.IgnoreCase))return "section";
  if(Regex.IsMatch(t,@"^Câu\s+\d+\b",RegexOptions.IgnoreCase)){if(!sol){var m=Regex.Match(Text(p),@"^\s*Câu\s+\d+\s*[:.]?\s*(?:\([^)]*điểm[^)]*\)\s*[:.]?\s*)?",RegexOptions.IgnoreCase);if(m.Success&&Text(p).Substring(m.Length).Trim()!=""){split=m.Length;return "body";}}return "question";}
  if(sol&&Regex.IsMatch(t,@"^-?\s*NV\s*\d+\s*:",RegexOptions.IgnoreCase))return "question";
  if(Regex.IsMatch(t,@"^[a-z]\)\s*Trái phiếu",RegexOptions.IgnoreCase)||Regex.IsMatch(t,@"^(Yêu cầu:?|Lợi thế:|Bất lợi:|Vai trò:)$")||Regex.IsMatch(t,@"^[a-z]\)$"))return "subheading";
  if(Regex.IsMatch(t,@"^[a-z]\)\s+\S")&&!Regex.IsMatch(t,@"^[a-z]\)\s*(Đúng|Sai)\b",RegexOptions.IgnoreCase)&&Bold(p))return "subheading";
  if(p.Element(W+"pPr")?.Element(W+"numPr")?.Element(W+"numId")!=null)return "list";
  if(p.Descendants(W+"br").Any()||p.Descendants(W+"tab").Any(x=>!x.Ancestors(W+"pPr").Any())||Regex.IsMatch(t,@"^(?:[- ]*TK\s+\d|Nợ\s+TK|Có\s+TK|Đồng thời\s*:|Đồng thời\s+(?:Nợ|Có)|ĐVT\b|Đơn vị tính\b)",RegexOptions.IgnoreCase))return "data";
  if(Marker(p)!=null)return "list";if(t==""||(t.Length<=90&&(t.EndsWith(":")||Regex.IsMatch(t,@"^[=≈]|^[\d,.]+(?:\s*[+*/−–-]\s*[\d,.]+)+"))))return "data";return "body";
 }
 static void Cut(XElement p,int from,int count){int pos=0;foreach(var t in p.Descendants(W+"t")){string s=t.Value;int lo=Math.Max(0,from-pos),hi=Math.Min(s.Length,from+count-pos);if(lo<hi)t.Value=s.Remove(lo,hi-lo);pos+=s.Length;t.SetAttributeValue(XNamespace.Xml+"space","preserve");}}
 static void ListLayout(XElement pp,int lvl){int left=Cm(N("list","text_cm")+lvl*N("list","level_step_cm")),hang=Cm(N("list","text_cm")-N("list","marker_cm"));Set(pp,"ind",A("left",left),A("hanging",hang));var tabs=Get(pp,"tabs");tabs.RemoveNodes();tabs.Add(E("tab",A("val","num"),A("pos",left)));}
 static void NativeList(XElement p,XElement nums,Mark m){
  int aid=nums.Elements(W+"abstractNum").Select(n=>(int)n.Attribute(W+"abstractNumId")).DefaultIfEmpty(-1).Max()+1,nid=nums.Elements(W+"num").Select(n=>(int)n.Attribute(W+"numId")).DefaultIfEmpty(0).Max()+1;
  var lvl=E("lvl",A("ilvl",0),V("start",m.Start),V("numFmt",m.Fmt),V("suff","tab"),V("lvlText",m.Pattern),V("lvlJc","left"));ListLayout(Get(lvl,"pPr"),0);RunStyle(Get(lvl,"rPr"),"body");
  var abs=E("abstractNum",A("abstractNumId",aid),V("multiLevelType","singleLevel"),lvl);var first=nums.Element(W+"num");if(first!=null)first.AddBeforeSelf(abs);else nums.Add(abs);
  nums.Add(E("num",A("numId",nid),V("abstractNumId",aid)));var np=Get(Get(p,"pPr",true),"numPr");Set(np,"ilvl",A("val",0));Set(np,"numId",A("val",nid));Cut(p,0,m.Length);
 }
 static void ParagraphStyle(XElement pp,string role,int split=0,int lvl=0,string t=""){
  bool heading=Heading(role)||split>0;Set(pp,"pStyle",A("val",S("semantic_styles",split>0?"question":role)));
  int before=role=="subheading"?Tw(N("paragraph","subheading_before_pt")):heading&&!new[]{"subject","exam_code","solution_title"}.Contains(role)?Tw(N("paragraph","heading_before_pt")):Tw(N("paragraph","before_pt"));
  Set(pp,"spacing",A("before",before),A("after",Tw(role=="list"?N("list","after_pt"):N("paragraph","after_pt"))),A("line",(int)Math.Round(240*(role=="table"?N("table","line_spacing"):N("paragraph","line_spacing")))),A("lineRule","auto"));
  Set(pp,"widowControl",A("val",1));if(heading||t.StartsWith("Nợ TK"))Set(pp,"keepNext",A("val",1));
  string align=new[]{"subject","exam_code","solution_title","equation","page_number"}.Contains(role)?"center":role=="body"&&split==0?S("paragraph","body_alignment"):role=="note"?S("paragraph","note_alignment"):role=="list"?S("list","alignment"):role=="table"?(Regex.IsMatch(t.Trim(),@"^[+−-]?[0-9][0-9., %]*$")?S("table","numeric_alignment"):S("table","text_alignment")):"left";
  Set(pp,"jc",A("val",align));if(role=="list"){ListLayout(pp,lvl);if(t.Length<=500)Set(pp,"keepLines",A("val",1));}
  else if(role!="data"||pp.Element(W+"tabs")==null)Set(pp,"ind",A("left",0),A("right",0),A("firstLine",role=="body"&&split==0?Cm(N("paragraph","first_line_cm")):0));
  RunStyle(Get(pp,"rPr"),role,heading&&split==0?(bool?)true:null,role=="equation");
 }
 static void StylePara(XElement p,string role,int split,bool sol){
  var pp=Get(p,"pPr",true);if(sol&&role!="solution_title")Remove(pp,"pageBreakBefore");
  int lvl=(int?)pp.Element(W+"numPr")?.Element(W+"ilvl")?.Attribute(W+"val")??0;ParagraphStyle(pp,role,split,lvl,Text(p));
  int pos=0;foreach(var r in p.Descendants(W+"r").Where(r=>!r.Ancestors(M+"oMath").Any()).ToList()){
   var ts=r.Elements(W+"t").ToList();string rt=String.Concat(ts.Select(v=>v.Value));int len=rt.Length;
   if(split>pos&&split<pos+len&&ts.Count==1&&r.Elements().All(z=>z.Name==W+"rPr"||z.Name==W+"t")){
    var right=new XElement(r);ts[0].Value=rt.Substring(0,split-pos);right.Element(W+"t").Value=rt.Substring(split-pos);ts[0].SetAttributeValue(XNamespace.Xml+"space","preserve");right.Element(W+"t").SetAttributeValue(XNamespace.Xml+"space","preserve");r.AddAfterSelf(right);RunStyle(Get(r,"rPr",true),"question",true);RunStyle(Get(right,"rPr",true),"body",false);
   }else RunStyle(Get(r,"rPr",true),split>0?(pos<split?"question":"body"):role,split>0?(bool?)(pos<split):Heading(role)?(bool?)true:null,role=="equation");
   pos+=len;
  }
  foreach(var r in p.Descendants(M+"r")){var rp=r.Element(W+"rPr");if(rp==null){rp=E("rPr");var mr=r.Element(M+"rPr");if(mr!=null)mr.AddAfterSelf(rp);else r.AddFirst(rp);}RunStyle(rp,"equation",null,true);}
 }
 static void Tables(XElement body){
  int width=Mm(N("paper","width_mm"))-2*Cm(N("paper","margin_cm"));
  foreach(var tbl in body.Descendants(W+"tbl")){
   var pr=Get(tbl,"tblPr",true);Set(pr,"tblW",A("w",width),A("type","dxa"));Set(pr,"tblLayout",A("type",S("table","column_width_mode")));
   var mar=Get(pr,"tblCellMar");foreach(var side in new[]{"top","left","bottom","right"})Set(mar,side,A("w",Cm(N("table",side=="left"||side=="right"?"padding_horizontal_cm":"padding_vertical_cm"))),A("type","dxa"));
   var borders=Get(pr,"tblBorders");foreach(var side in new[]{"top","left","bottom","right","insideH","insideV"})Set(borders,side,A("val","single"),A("sz",4),A("color",S("table","border_color")));
   var cols=tbl.Element(W+"tblGrid")?.Elements(W+"gridCol").ToList();if(cols==null||cols.Count==0)continue;
   int total=cols.Sum(c=>Math.Max(1,(int?)c.Attribute(W+"w")??1));var widths=cols.Select(c=>(int)Math.Round((double)width*Math.Max(1,(int?)c.Attribute(W+"w")??1)/total)).ToArray();widths[widths.Length-1]+=width-widths.Sum();for(int k=0;k<cols.Count;k++)cols[k].SetAttributeValue(W+"w",widths[k]);
   int i=0;foreach(var row in tbl.Elements(W+"tr")){
    var rp=Get(row,"trPr",true);Set(rp,"cantSplit",A("val",1));if(i==0)Set(rp,"tblHeader",A("val",1));int col=0;
    bool totalRow=row.Elements(W+"tc").Any(c=>Regex.IsMatch(Text(c).Trim(),@"^(Tổng cộng|Cộng|Tổng số|Total|Grand total)\s*[:.]?$",RegexOptions.IgnoreCase));
    foreach(var cell in row.Elements(W+"tc")){var cp=Get(cell,"tcPr",true);int span=(int?)cp.Element(W+"gridSpan")?.Attribute(W+"val")??1;Set(cp,"tcW",A("w",widths.Skip(col).Take(span).Sum()),A("type","dxa"));col+=span;Remove(cp,"tcMar");if(i==0)Set(cp,"shd",A("fill",S("table","header_fill")));if(i==0||totalRow)foreach(var r in cell.Descendants(W+"r").Where(r=>r.Element(W+"t")!=null))RunStyle(Get(r,"rPr",true),"table",true);}
    i++;
   }
  }
 }
 static void Sections(Dictionary<string,byte[]> d,XElement body){
  var fp=E("p",E("pPr",V("pStyle",S("semantic_styles","page_number")),E("spacing",A("before",0),A("after",0),A("line",240),A("lineRule","auto")),V("jc","center")),E("fldSimple",A("instr","PAGE"),Run("1")));
  RunStyle(Get(fp.Element(W+"pPr"),"rPr"),"page_number");RunStyle(Get(fp.Descendants(W+"r").First(),"rPr",true),"page_number");OrderAll(fp);
  string id=Part(d,"style-page-footer","footer",E("ftr",fp));int i=0;
  foreach(var sec in body.Descendants(W+"sectPr")){Remove(sec,"footerReference","pgNumType");foreach(var typ in new[]{"first","even","default"})sec.AddFirst(E("footerReference",A("type",typ),new XAttribute(R+"id",id)));Set(sec,"pgSz",A("w",Mm(N("paper","width_mm"))),A("h",Mm(N("paper","height_mm"))));int mar=Cm(N("paper","margin_cm")),hf=Cm(N("paper","header_footer_cm"));Set(sec,"pgMar",A("left",mar),A("right",mar),A("top",mar),A("bottom",mar),A("header",hf),A("footer",hf),A("gutter",0));if(i++==0)Set(sec,"pgNumType",A("start",1));}
 }
 static void Order(XElement p,string order){var rank=order.Split(' ').Select((s,i)=>new{s,i}).ToDictionary(x=>x.s,x=>x.i);var nodes=p.Elements().OrderBy(x=>rank.ContainsKey(x.Name.LocalName)?rank[x.Name.LocalName]:999).ToList();p.RemoveNodes();p.Add(nodes);}
 static void OrderAll(XElement root){
  foreach(var p in root.DescendantsAndSelf(W+"pPr"))Order(p,"pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi adjustRightInd snapToGrid spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection textAlignment textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange");
  foreach(var p in root.DescendantsAndSelf(W+"rPr"))Order(p,"rStyle rFonts b bCs i iCs caps smallCaps strike dstrike outline shadow emboss imprint noProof snapToGrid vanish webHidden color spacing w kern position sz szCs highlight u effect bdr shd fitText vertAlign rtl cs em lang eastAsianLayout specVanish oMath rPrChange");
  foreach(var p in root.DescendantsAndSelf(W+"sectPr"))Order(p,"headerReference footerReference footnotePr endnotePr type pgSz pgMar paperSrc pgBorders lnNumType pgNumType cols formProt vAlign noEndnote titlePg textDirection bidi rtlGutter docGrid printerSettings sectPrChange");
  foreach(var p in root.DescendantsAndSelf(W+"tblPr"))Order(p,"tblStyle tblpPr tblOverlap bidiVisual tblStyleRowBandSize tblStyleColBandSize tblW jc tblCellSpacing tblInd tblBorders shd tblLayout tblCellMar tblLook tblCaption tblDescription tblPrChange");
  foreach(var p in root.DescendantsAndSelf(W+"tcPr"))Order(p,"cnfStyle tcW gridSpan hMerge vMerge tcBorders shd noWrap tcMar textDirection tcFitText vAlign hideMark tcPrChange");
  foreach(var p in root.DescendantsAndSelf(W+"style"))Order(p,"name aliases basedOn next link autoRedefine hidden uiPriority semiHidden unhideWhenUsed qFormat locked personal personalCompose personalReply rsid pPr rPr tblPr trPr tcPr tblStylePr");
 }
 static string MathSignature(XElement body)=>String.Join("\n",body.Descendants(M+"oMath").Select(x=>{var y=new XElement(x);y.Descendants(W+"rPr").Remove();return y.ToString(SaveOptions.DisableFormatting);}));
 static void Normalize(Dictionary<string,byte[]> d,string kind){
  var x=Xml(d,"word/document.xml");var body=x.Root.Element(W+"body");if(body==null)throw new IOException("No DOCX body");
  string first=body.Elements(W+"p").Select(Text).FirstOrDefault(t=>t.Trim()!="")??"";
  bool sol=kind=="solution"||(kind=="auto"&&(Title(first)||Regex.IsMatch(first,@"^Đề\s+\d",RegexOptions.IgnoreCase)));
  bool examOnly=!sol&&!body.Elements(W+"p").Any(p=>Title(Text(p)));
  var last=body.Elements().LastOrDefault(e=>e.Name==W+"p"||e.Name==W+"tbl");
  if(examOnly&&last?.Name==W+"tbl")body.Element(W+"sectPr").AddBeforeSelf(E("p"));
  if(!sol){
   var ps=body.Elements(W+"p").TakeWhile(p=>!Title(Text(p))).ToList();
   Func<XElement,bool> option=p=>Regex.IsMatch(Text(p),@"^\s*[A-H]\s*[.)]");
   for(int i=0;i<ps.Count;i++){if(!option(ps[i]))continue;int j=i+1;while(j<ps.Count&&option(ps[j]))j++;if(j-i>=2){int start=i;for(int k=i-1;k>=Math.Max(0,i-3);k--){if(option(ps[k])||Regex.IsMatch(Text(ps[k]),@"^Phần\s+[IVX]+",RegexOptions.IgnoreCase))break;start=k;if(Regex.IsMatch(Text(ps[k]),@"^Câu\s+\d+",RegexOptions.IgnoreCase))break;}if(j-start<=10&&ps.Skip(start).Take(j-start).Sum(p=>Text(p).Length)<=1600){for(int k=start;k<j;k++)Set(Get(ps[k],"pPr",true),"keepNext",A("val",k==j-1?0:1));for(int k=i;k<j;k++)Set(Get(ps[k],"pPr",true),"keepLines",A("val",1));}}i=j-1;}
  }
  var math=MathSignature(body);
  var nums=d.ContainsKey("word/numbering.xml")?Xml(d,"word/numbering.xml").Root:E("numbering");
  foreach(var l in nums.Descendants(W+"lvl")){if((string)l.Element(W+"numFmt")?.Attribute(W+"val")=="bullet")Set(l,"lvlText",A("val",S("list","bullet_character")));ListLayout(Get(l,"pPr"),(int?)l.Attribute(W+"ilvl")??0);RunStyle(Get(l,"rPr"),"body");}
  foreach(var block in body.Elements().ToList()){
   if(block.Name==W+"p"&&Title(Text(block)))sol=true;
   var ps=block.Name==W+"p"?new[]{block}:block.Descendants(W+"p").ToArray();
   foreach(var p in ps){
    int split;string role=Role(p,sol,out split);string before=Text(p);
    if(role=="list"&&p.Element(W+"pPr")?.Element(W+"numPr")?.Element(W+"numId")==null){var mark=Marker(p);if(mark!=null){NativeList(p,nums,mark);before=before.Substring(mark.Length);}}
    if(sol){
     foreach(var t in p.Descendants(W+"t").Where(t=>!t.Ancestors(M+"oMath").Any()))foreach(var rep in cfg.GetProperty("character").GetProperty("solution_punctuation_replacements").EnumerateObject())t.Value=t.Value.Replace(rep.Name,rep.Value.GetString());
     if(role=="question"&&cfg.GetProperty("paragraph").GetProperty("omit_solution_question_points").GetBoolean()){var match=Regex.Match(Text(p),@"^\s*Câu\s+\d+(?:\.\d+)?[.:]?([ \t]*\(\s*\d+(?:[.,]\d+)?\s*điểm\s*\))",RegexOptions.IgnoreCase);if(match.Success)Cut(p,match.Groups[1].Index,match.Groups[1].Length);}
     if(role=="body"&&cfg.GetProperty("character").GetProperty("trim_redundant_prose_spaces").GetBoolean()&&!p.Descendants(W+"br").Any()&&!p.Descendants(W+"tab").Any(t=>!t.Ancestors(W+"pPr").Any())&&!p.Descendants(M+"oMath").Any()&&!p.Descendants(W+"drawing").Any()&&!p.Descendants(W+"fldChar").Any()&&!Regex.IsMatch(Text(p),@"\d {2,}\d")){
      bool start=true,space=false;var ts=p.Descendants(W+"t").ToList();foreach(var t in ts){var b=new StringBuilder();foreach(char c in t.Value){if(c==' '){if(start||space)continue;space=true;}else{start=false;space=false;}b.Append(c);}t.Value=b.ToString();t.SetAttributeValue(XNamespace.Xml+"space","preserve");}var final=ts.LastOrDefault(t=>t.Value!="");if(final!=null)final.Value=final.Value.TrimEnd(' ');
     }
    }else if(Text(p)!=before)throw new IOException("Exam text changed");
    string content=Text(p);StylePara(p,role,split,sol);if(Text(p)!=content)throw new IOException("Styling changed text");
   }
  }
  if(nums.Elements().Any()){OrderAll(nums);Part(d,"numbering","numbering",nums);}
  Tables(body);Sections(d,body);if(math!=MathSignature(body))throw new IOException("Equation changed");
  var st=d.ContainsKey("word/styles.xml")?Xml(d,"word/styles.xml").Root:E("styles");
  foreach(var prop in cfg.GetProperty("semantic_styles").EnumerateObject()){
   string role=prop.Name,sid=prop.Value.GetString();if(role=="solution_title")continue;
   var style=st.Elements(W+"style").FirstOrDefault(v=>(string)v.Attribute(W+"styleId")==sid);
   if(style==null){style=E("style",A("type","paragraph"),A("styleId",sid),V("name",new Dictionary<string,string>{{"Heading1","heading 1"},{"Heading2","heading 2"},{"Heading3","heading 3"},{"BodyText","Body Text"},{"ListParagraph","List Paragraph"}}.TryGetValue(sid,out var name)?name:sid),V("basedOn","Normal"));st.Add(style);}
   var pp=Get(style,"pPr");Remove(pp,"numPr","tabs","ind","jc","spacing","keepNext","keepLines","widowControl","outlineLvl","pStyle");
   ParagraphStyle(pp,role);Remove(pp,"pStyle");RunStyle(Get(style,"rPr"),role,Heading(role));
   if(Heading(role)){Set(style,"next",A("val","BodyText"));Get(style,"qFormat");}
   if(role=="section"||role=="question"||role=="subheading")Set(pp,"outlineLvl",A("val",role=="section"?0:role=="question"?1:2));
  }
  var defaults=Get(st,"docDefaults",true);RunStyle(Get(Get(defaults,"rPrDefault"),"rPr"),"body");
  OrderAll(st);OrderAll(x.Root);Put(d,"word/styles.xml",st);Put(d,"word/document.xml",x);
 }
 public static void Build(string md,string output,string kind,bool force){
  Output(output,force,md);var lines=File.ReadAllLines(md);string first=Regex.Replace(lines.FirstOrDefault(l=>!String.IsNullOrWhiteSpace(l))?.Trim()??"",@"^#{1,6}\s+","");
  bool sol=kind=="solution"||(kind=="auto"&&(Title(first)||Regex.IsMatch(first,@"^Đề\s+\d",RegexOptions.IgnoreCase)));
  var d=Package(Markdown(md,sol));Normalize(d,kind);Save(d,output,force,md);
 }
 public static void NormalizeFile(string input,string output,string kind,bool force){Output(output,force,input);var d=Read(input);Normalize(d,kind);Save(d,output,force,input);}
 public static void Append(string exam,string md,string output,string title,bool force){
  Output(output,force,exam,md);var d=Read(exam);var x=Xml(d,"word/document.xml");var body=x.Root.Element(W+"body");
  if(body.Elements(W+"p").Any(p=>Title(Text(p)))||d.Keys.Any(k=>k.StartsWith("word/solution-")))throw new IOException("Source already contains solution");
  var sec=body.Element(W+"sectPr");var last=body.Elements().LastOrDefault(e=>e.Name==W+"p"||e.Name==W+"tbl");
  if(sec==null||last?.Name!=W+"p")throw new IOException("Normalize and render the exam-only baseline first");
  if(String.IsNullOrWhiteSpace(title))title="LỜI GIẢI - ĐỀ SỐ "+Regex.Replace(Path.GetFileNameWithoutExtension(exam),"^de_","").Replace('_','.');
  if(!Title(title))throw new FormatException("Solution title must identify exam");
  var pp=Get(last,"pPr",true);if(pp.Element(W+"sectPr")!=null)throw new IOException("Already has terminal section");sec.Remove();pp.Add(new XElement(sec));
  var next=new XElement(sec);Remove(next,"headerReference","footerReference","pgNumType","titlePg");Set(next,"type",A("val","nextPage"));
  string hid=Part(d,"solution-header","header",E("hdr",E("p")));foreach(var typ in new[]{"default","even","first"})next.AddFirst(E("headerReference",A("type",typ),new XAttribute(R+"id",hid)));
  body.Add(Markdown(md,true,title),next);Put(d,"word/document.xml",x);Normalize(d,"auto");Save(d,output,force,exam,md);
 }
 public static void Simplify(string input,string output,string subject,string code,bool tt107,bool force){
  Output(output,force,input);var d=Read(input);var x=Xml(d,"word/document.xml");var body=x.Root.Element(W+"body");
  var first=body.Elements(W+"p").FirstOrDefault();if(first!=null&&Text(first).Trim().StartsWith("MÔN THI:",StringComparison.OrdinalIgnoreCase))throw new IOException("Already simplified");
  if(first!=null&&Regex.IsMatch(Text(first).Trim(),@"^ĐỀ SỐ\s*:?\s*[\d.]+$",RegexOptions.IgnoreCase))first.Remove();
  foreach(var p in body.Elements().TakeWhile(p=>!(p.Name==W+"p"&&Title(Text(p)))).ToList()){
   p.Descendants(W+"pageBreakBefore").Remove();p.Descendants(W+"lastRenderedPageBreak").Remove();p.Descendants(W+"br").Where(b=>(string)b.Attribute(W+"type")=="page").Remove();
   foreach(var b in p.Descendants(W+"br").Where(b=>(string)b.Attribute(W+"type")==null||(string)b.Attribute(W+"type")=="textWrapping").ToList())b.ReplaceWith(E("t",new XAttribute(XNamespace.Xml+"space","preserve")," "));
  }
  var blocks=body.Elements().ToList();int boundary=blocks.FindIndex(p=>p.Name==W+"p"&&Title(Text(p)));var examSections=(boundary<0?body.Descendants(W+"sectPr"):blocks.Take(boundary).SelectMany(p=>p.DescendantsAndSelf(W+"sectPr"))).ToList();foreach(var s in examSections)Remove(s,"headerReference","footerReference","titlePg");
  if(tt107)body.AddFirst(Para("Chế độ tài khoản: Thông tư 107/2017/TT-BTC."));
  body.AddFirst(Para("ĐỀ SỐ "+code,true));body.AddFirst(Para("MÔN THI: "+subject.ToUpperInvariant(),true));
  Put(d,"word/document.xml",x);Normalize(d,"auto");Save(d,output,force,input);
 }
}
