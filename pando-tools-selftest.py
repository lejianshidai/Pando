import pathlib,tempfile,subprocess,sys
s=pathlib.Path(sys.argv[1]).read_text()
a=s.index('private enum PandoPublicWeb'); b=s.index('    static func read(',a)
d=s.index('private enum PandoTerminalPolicy'); e=s.index('// A file-writing turn',d)
code='import Foundation\n'+s[a:b]+'\n}\n'+s[d:e]+r'''
func check(_ success: @autoclosure () -> Bool, _ name: String) { if !success() { fatalError(name) } }
check(PandoPublicWeb.approvedURL("https://example.org/page") != nil, "valid")
for url in ["http://example.org", "https://localhost", "https://127.0.0.1", "https://[::1]", "https://device.local", "https://private.internal", "https://user:secret@example.org/", "https://example.org:4711"] {
    check(PandoPublicWeb.approvedURL(url) == nil, "deny " + url)
}
check(PandoPublicWeb.links(in: "读 https://example.org/a。").contains("https://example.org/a"), "explicit input")
check(PandoTerminalPolicy.requestsTerminal("运行代码测试"), "intent")
check(!PandoTerminalPolicy.requestsTerminal("你好"), "no terminal for chat")
check(PandoTerminalPolicy.accepts("printf 'hello'"), "safe review")
check(!PandoTerminalPolicy.accepts(""), "empty")
check(!PandoTerminalPolicy.accepts(String(repeating: "x", count: 6001)), "length")
check(!PandoTerminalPolicy.accepts("ls\u{1B}"), "control character")
check(!PandoTerminalPolicy.accepts("ls\u{202E}"), "bidi spoofing")
let temp = FileManager.default.temporaryDirectory.appendingPathComponent(UUID().uuidString, isDirectory: true)
try FileManager.default.createDirectory(at: temp, withIntermediateDirectories: true)
defer { try? FileManager.default.removeItem(at: temp) }
func run(_ command: String) throws -> (Int32, Data) {
    // Exercise the ACTUAL wrapper logic on the build Mac. Only substitute
    // the iSH busybox path and guest workspace for this host fixture.
    let script = PandoTerminalPolicy.script(command)
        .replacingOccurrences(of: "cd /var/minis/workspace", with: "cd " + PandoTerminalPolicy.shellQuote(temp.path))
        .replacingOccurrences(of: "/bin/busybox ", with: "")
    let process = Process()
    process.executableURL = URL(fileURLWithPath: "/bin/sh")
    process.arguments = ["-c", script]
    let pipe = Pipe()
    process.standardOutput = pipe
    process.standardError = pipe
    try process.run()
    let output = pipe.fileHandleForReading.readDataToEndOfFile()
    process.waitUntilExit()
    return (process.terminationStatus, output)
}
let result = try run("printf '%s' \"Pando's test\" > result.txt; cat result.txt")
check(result.0 == 0 && String(decoding: result.1, as: UTF8.self) == "Pando's test", "real shell file and quoted content")
check((try? String(contentsOf: temp.appendingPathComponent("result.txt"), encoding: .utf8)) == "Pando's test", "file exists")
let failure = try run("printf trouble >&2; exit 7")
check(failure.0 == 7 && String(decoding: failure.1, as: UTF8.self) == "trouble", "stderr and exit")
let bounded = try run("yes Pando | head -c 35000; exit 3")
check(bounded.0 == 3 && bounded.1.count == 8192, "output bounded; real command status")
print("PASS shell wrapper, file creation, quoted argument, exit status, bounded output and URL scope (host fixture; not iPhone iSH)")
'''
with tempfile.TemporaryDirectory() as d:
    p=pathlib.Path(d)/"test.swift";p.write_text(code);subprocess.run(["swift",str(p)],check=True)

# Generate real independent compressed OOXML input fixtures, run the ACTUAL
# Swift importer/exporter, then reopen its output using Python's ZIP/XML parsers.
# No UIKit in host fixture, so PDF export and Photos/Files UI need iOS testing.
import zipfile
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape
office_source=s[s.index('private struct PandoOfficeDocument'):s.index('private enum PandoOfflineTools')]
wordns='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
sheetns='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
def make_zip(path, entries):
    with zipfile.ZipFile(path,'w',compression=zipfile.ZIP_DEFLATED) as z:
        for name,body in entries.items(): z.writestr(name,body)
with tempfile.TemporaryDirectory() as td:
    base=pathlib.Path(td)
    cells=lambda row:'<w:tr>'+''.join('<w:tc><w:p><w:r><w:t>'+escape(v)+'</w:t></w:r></w:p></w:tc>' for v in row)+'</w:tr>'
    make_zip(base/'input.docx',{'word/document.xml':f'<w:document xmlns:w="{wordns}"><w:body><w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>项目清单</w:t></w:r></w:p><w:p><w:r><w:t>心理辅导室 &amp; Pando</w:t></w:r></w:p><w:tbl>{cells(["设备","数量"])}{cells(["课桌椅","3"])}</w:tbl></w:body></w:document>'})
    make_zip(base/'input.xlsx',{'xl/sharedStrings.xml':f'<sst xmlns="{sheetns}"><si><t>设备</t></si><si><t>数量</t></si></sst>','xl/worksheets/sheet1.xml':f'<worksheet xmlns="{sheetns}"><sheetData><row r="1"><c r="A1" t="s"><v>0</v></c><c r="B1" t="s"><v>1</v></c></row><row r="2"><c r="A2" t="inlineStr"><is><t>课桌椅</t></is></c><c r="B2"><v>3</v></c></row></sheetData></worksheet>'})
    make_zip(base/'input.pptx',{'ppt/slides/slide1.xml':'<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:sp><a:p><a:r><a:t>年度汇报</a:t></a:r></a:p></p:sp></p:sld>'})
    make_zip(base/'bad.docx',{'word/document.xml':'<!DOCTYPE x [<!ENTITY bad "bad">]><x>&bad;</x>'})
    shell='import Foundation\nimport Compression\n#if canImport(FoundationXML)\nimport FoundationXML\n#endif\n'+office_source+r'''
let base = URL(fileURLWithPath: CommandLine.arguments[1], isDirectory:true)
func check(_ ok: @autoclosure () -> Bool, _ label: String) { if !ok() { fatalError(label) } }
private let word = try PandoOffice.read(base.appendingPathComponent("input.docx"))
check(word.markdown.contains("# 项目清单"), "Word heading")
check(word.markdown.contains("心理辅导室 & Pando"), "XML escaped text")
check(word.table == [["设备","数量"],["课桌椅","3"]], "Word table import")
private let excel = try PandoOffice.read(base.appendingPathComponent("input.xlsx"))
check(excel.table == word.table, "Excel shared strings, inline strings and numeric cells")
private let slides = try PandoOffice.read(base.appendingPathComponent("input.pptx"))
check(slides.markdown.contains("年度汇报"), "PowerPoint text")
try PandoOffice.export(word.markdown,format:"docx").write(to:base.appendingPathComponent("output.docx"))
private let authored = try PandoOffice.read(base.appendingPathComponent("output.docx"))
check(authored.table == word.table && authored.markdown.contains("项目清单"),"DOCX roundtrip")
try PandoOffice.export("设备,数量,编号,公式样文本\n课桌椅,3,001,=1+1",format:"xlsx").write(to:base.appendingPathComponent("output.xlsx"))
private let authoredXLSX = try PandoOffice.read(base.appendingPathComponent("output.xlsx"))
check(authoredXLSX.table == [["设备","数量","编号","公式样文本"],["课桌椅","3","001","=1+1"]],"XLSX roundtrip")
try PandoOffice.export(word.markdown,format:"rtf").write(to:base.appendingPathComponent("output.rtf"))
try PandoOffice.export(word.markdown,format:"html").write(to:base.appendingPathComponent("output.html"))
do { _ = try PandoOffice.read(base.appendingPathComponent("bad.docx")); fatalError("DTD accepted") } catch {}
print("PASS actual Swift DOCX/XLSX/PPTX import; DOCX/XLSX export and roundtrip; XML entity rejection")
'''
    fixture=base/'office.swift';fixture.write_text(shell)
    subprocess.run(['swift',str(fixture),str(base)],check=True)
    for name in ('output.docx','output.xlsx'):
        with zipfile.ZipFile(base/name) as z:
            assert z.testzip() is None
            assert '[Content_Types].xml' in z.namelist() and '_rels/.rels' in z.namelist()
            for member in z.namelist(): ET.fromstring(z.read(member))
    with zipfile.ZipFile(base/'output.xlsx') as z:
        root=ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
        ns={'s':sheetns}
        found={c.get('r'):c for c in root.findall('.//s:c',ns)}
        assert found['B2'].find('s:v',ns).text=='3'
        assert found['C2'].find('s:is/s:t',ns).text=='001'
        assert found['D2'].find('s:is/s:t',ns).text=='=1+1' and found['D2'].find('s:f',ns) is None
    assert (base/'output.rtf').read_bytes().startswith(b'{\\rtf1')
    assert '心理辅导室 &amp; Pando' in (base/'output.html').read_text()
    print('PASS independent ZIP CRC/XML checks, spreadsheet numeric cell and literal formula-like string, RTF/HTML')
