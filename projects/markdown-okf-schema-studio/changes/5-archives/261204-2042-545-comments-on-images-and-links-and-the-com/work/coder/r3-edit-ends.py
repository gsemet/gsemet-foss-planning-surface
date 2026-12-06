import sys

path = sys.argv[1]
raw = open(path, "rb").read().decode("utf-8")


def swap(old, new):
    global raw
    assert raw.count(old) == 1, old
    raw = raw.replace(old, new)


eol = "\r\n" if "\r\n" in raw else "\n"
swap('  // Whether no text of the next line goes on from this one: a heading, or what follows breaks it.',
     '  const quoteDepth = (number: number): number => lineAt(number).slice(0, -rowAt(number).length || undefined).split(">").length;')
swap('  const endsText = (number: number): boolean =>' + eol + '    number === table.starts.length || HEADING.test(rowAt(number)) || TEXT_BREAK.test(rowAt(number + 1));',
     eol.join([
         '  // Whether no text of the next line goes on from this one: the last line, a heading, a table row',
         '  // before another, or a next line that starts a block or a quote.',
         '  const endsText = (number: number, pipes: boolean): boolean =>',
         '    number === table.starts.length || HEADING.test(rowAt(number)) || TEXT_BREAK.test(rowAt(number + 1))',
         '    || quoteDepth(number + 1) > quoteDepth(number) || (pipes && rowAt(number + 1).includes("|"));',
     ]))
swap('(pipes || endsText(current))', 'endsText(current, pipes)')
open(path, "wb").write(raw.encode("utf-8"))
