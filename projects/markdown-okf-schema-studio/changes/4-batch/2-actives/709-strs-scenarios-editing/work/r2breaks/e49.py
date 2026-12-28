L = "src/page/features/blankLines.ts"
H = "src/page/features/blankRunHosts.ts"
P = ["page/runtimeBlankLines.test.ts"]
BREAKS = [
  ("no-start-point", L, 'const start = points.find((point) => hasClass(point, `${INSERT_POINT_CLASS}--start`));', 'const start = points.find(() => false) as HTMLElement | undefined;', P),
  ("first-run-appended", L, "      } else {\n        content?.insertBefore(block, content.firstChild);\n      }", "      } else {\n        content?.appendChild(block);\n      }", P),
  ("included-shown", H, ["|| rt.blocks.isIncludedBlock(top)) return undefined;", "!rt.blocks.isIncludedBlock(holder) && kindOf"], [") return undefined;", "kindOf"], P),
  ("div-is-container", H, 'return hasClass(element, "myst-card") || hasClass(element, "myst-grid-item") ? "directive" : undefined;', 'return "directive";', P),
  ("table-is-container", H, '    default:\n      return undefined;\n  }\n}\n\n/** The footnote', '    case "TABLE":\n      return "directive";\n    default:\n      return undefined;\n  }\n}\n\n/** The footnote', P),
  ("end-run-short", "src/core/mapping/blankRuns.ts", "shown.push({ line: first, endLine: run.endLine });", "shown.push({ line: first, endLine: Math.min(run.endLine, lineCount - 1) });", ["core/mapping/blankRuns.test.ts"]),
  ("directive-lines-box-only", "src/core/render/mystBoxLines.ts", 'if (scope.owner && (scope.inBox || child.type === "code" || child.type === "math"))', "if (scope.owner && scope.inBox)", ["core/render/blankRunsList.test.ts", "core/render/lineMarkerCodeLines.test.ts"]),
]
