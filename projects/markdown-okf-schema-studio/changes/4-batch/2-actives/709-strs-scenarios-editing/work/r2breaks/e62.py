BREAKS=[("065 later row end", "src/core/mapping/rawCopyBalance.ts",
  "end = scan.lines[row <= 1 ? last.table.firstLine + 1 : last.line]!.end;",
  "end = scan.lines[row <= 1 ? last.table.firstLine + 1 : Math.min(last.line, first && first.line > first.table.firstLine + 1 ? first.line : last.line)]!.end;",
  ["core/mapping/rawCopyBalanceBlocks.test.ts"])]
