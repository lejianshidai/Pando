# Extract the exact Swift helper from the app source; run this on a Swift-equipped computer.
import pathlib, subprocess, sys, tempfile
p=pathlib.Path(sys.argv[1]).read_text()
a=p.index('private enum PandoArtifactEnvelope')
b=p.index('@MainActor\nprivate final class PandoLocalModelLabState',a)
n=p.index('    static func artifactName(')
e=p.index('\n    }\n}',n)+6
code='import Foundation\nprivate enum PandoOfflineTools {\n'+p[n:e]+'\n}\n'+p[a:b]+'''
func check(_ condition: @autoclosure () -> Bool, _ label: String) {
  if !condition() { fatalError(label) }
}
check(PandoArtifactEnvelope.wantsFile("生成一份 Markdown 文件测试"), "explicit")
check(PandoArtifactEnvelope.wantsFile("创建一个 HTML，内容是 SVG 绘制一个鹈鹕骑自行车的 2D 动画"), "real iPhone HTML request")
check(PandoArtifactEnvelope.wantsFile("写一个 Python 文件"), "code file")
check(!PandoArtifactEnvelope.wantsFile("如何创建 HTML"), "HTML explanation not file action")
check(PandoArtifactEnvelope.requestedFormat("把 Word 转成 PDF") == "pdf", "target rather than source")
check(PandoArtifactEnvelope.plainConversion("把 Word 转成 PDF") == "pdf", "direct conversion")
check(PandoArtifactEnvelope.plainConversion("把 Word 总结后转成 PDF") == nil, "semantic transformation")
check(PandoArtifactEnvelope.requestedFormat("创建一个 HTML，内容是 SVG 绘制") == "html", "HTML contains SVG")
check(PandoArtifactEnvelope.wantsFile("做份 Excel 表格"), "natural office request")
check(PandoArtifactEnvelope.parseRequested("<html><body><svg></svg></body></html>", request: "创建一个 HTML，内容是 SVG 动画")?.filename == "pando-output.html", "recover complete raw HTML")
check(PandoArtifactEnvelope.parseRequested("<html><body><svg>", request: "创建一个 HTML") == nil, "never save truncated HTML")
check(PandoArtifactEnvelope.parseRequested("<svg></svg>", request: "创建一个 SVG")?.filename == "pando-output.svg", "recover complete SVG")

check(!PandoArtifactEnvelope.wantsFile("不要创建文件"), "negative")
check(!PandoArtifactEnvelope.wantsFile("如何生成 Markdown 文件"), "how to")
let ok = "[[PANDO_FILE:markdown_test.md]]\\n# 标题\\n**正文**\\n[[PANDO_FILE_END]]"
check(PandoArtifactEnvelope.parse(ok)?.filename == "markdown_test.md", "filename")
check(PandoArtifactEnvelope.parse(ok)?.content == "# 标题\\n**正文**", "body")
check(PandoArtifactEnvelope.parse("[[PANDO_FILE:bad.md]]\\n半截") == nil, "incomplete")
check(PandoArtifactEnvelope.parse("[[PANDO_FILE:../secret.md]]\\n内容\\n[[PANDO_FILE_END]]") == nil, "traversal")
check(PandoArtifactEnvelope.parse("[[PANDO_FILE:bad.exe]]\\n内容\\n[[PANDO_FILE_END]]") == nil, "forbidden suffix")
check(PandoArtifactEnvelope.parse(ok + "extra") == nil, "trailing text")
check(PandoArtifactEnvelope.visibleAnswer("前言<tool_call>\\n<function=save_artifact>\\n内容") == "前言", "raw XML not visible")
check(PandoArtifactEnvelope.visibleAnswer("前言<tool_ca") == "前言", "split tag")
check(PandoArtifactEnvelope.visibleAnswer("**正常回答**") == "**正常回答**", "normal")
print("PASS Pando artifact protocol, intent, complete body, path safety, raw tag shielding")
'''
with tempfile.TemporaryDirectory() as d:
    test=pathlib.Path(d)/'test.swift'; test.write_text(code)
    subprocess.run(['swift',str(test)],check=True)
