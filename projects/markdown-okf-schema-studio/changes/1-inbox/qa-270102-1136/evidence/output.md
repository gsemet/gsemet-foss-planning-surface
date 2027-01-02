# Command output

One clean run per finding, on unchanged fixtures. Home folder replaced by `<home>`.

```text
## Multi-file drop (s-drop2.mjs)
  selected                         ["blue.png","data.csv","plain.md"]
  drag data                        [["resourceurls","[\"…/ws/assets/blue.png\",\"…/ws/docs/plain.md\",\"…/ws/docs/data.csv\"]"],["text/uri-list","…/ws/assets/blue.png"],["application/vnd.code.uri-list","…/ws/assets/blue.png\r\n…/ws/docs/plain.md\r\n…/ws/docs/data.csv"]]
  iframe pointer-events            [["auto",true]]
  page events                      [["dragenter"],["dragover"],["drop",true,"…/ws/assets/blue.png",3,155,"true"]]
  status                           ["Preview ready"]
  dirty after Ctrl+S (no click)    true
  dirty after click + Ctrl+S       false
image + md + csv, dropped on the lower half of the last paragraph "# Drop page\n\nFirst drop paragraph.\n\n![blue](assets/blue.png)\n\nSecond drop paragraph.\n"
  after one Ctrl+Z                 "# Drop page\n\nFirst drop paragraph.\n\nSecond drop paragraph.\n"
## Drop marker position (s-pos.mjs)
rects                              {"p":[["First drop par",101,124],["Second drop pa",138,160]],"bars":[["1",101,0],["3",138,0],["5",174,0]]}
marker after line, by pointer      [["First ",0.2,106,"1"],["First ",0.6,115,"1"],["First ",0.8,119,"1"],["First ",0.95,122,"3"],["Second",0.2,142,"3"],["Second",0.6,151,"3"],["Second",0.8,155,"3"],["Second",0.95,159,"5"]]
## Replace on a match it cannot replace (s-find2.mjs)
Enter #1 bar                       "1 of 12 1 match cannot be replaced from the preview"
  changed lines                    ["Release 2026-11-03 and 2027-01-02 are dates."]
Enter #2 bar                       "1 of 12 1 match cannot be replaced from the preview"
  changed lines                    ["Release 2026-11-03 and 2027-01-02 are dates."]
Enter #3 bar                       "1 of 12 1 match cannot be replaced from the preview"
  changed lines                    ["Release 2026-11-03 and 2027-01-02 are dates."]
Replace button bar                 "1 of 12 1 match cannot be replaced from the preview"
  changed lines                    ["Release 2026-11-03 and 2027-01-02 are dates."]
after Next                         "2 of 12 1 match cannot be replaced from the preview"
  Enter: changed lines             ["# pear heading","Release 2026-11-03 and 2027-01-02 are dates."]
  bar                              "2 of 11 Replaced 1 match"
date regex                         "1 of 2"
regex replace all                  ["Release 03/11/2026 (2026-11-03) $ and 02/01/2027 (2027-01-02) $ are dates."]
open editor: bar                   {"text":"1 of 2 Replaced 2 matches","disabled":[false,true]}
## Ctrl+Shift+V (s-paste3.mjs)
page events                        [["keydown","Control",true,false,false],["keydown","Shift",true,true,false],["keydown","v",true,true,true],["keydown","Control",true,false,false],["keydown","Shift",true,true,false],["keydown","V",true,true,true]]
text box                           ["First history line."]
workbench input Ctrl+Shift+V       ">https://example.com/plain"
## Rich paste at the end of a paragraph (s-rich.mjs)
disk                               "# Paste page\n\nAlpha paragraph.## Head\n\n- one\n- two\n\nBravo paragraph.\n\nCharlie paragraph.\n"
## Spreadsheet cell with a line break (s-table.mjs)
after paste                        "# Table page\n\n| Task | Owner |  |\n| --- | --- | --- |\n| alpha | Bo\\|b | x |\n| beta | \"two |  |\n| lines\" | y   |  |\n| gamma | **c** |  |\n\nAfter table.\n"
focus/state                        {"ta":[],"sel":null,"status":["Preview ready"]}
after one Ctrl+Z                   "# Table page\n\n| Task | Owner |\n| --- | --- |\n| one | Ann |\n\nAfter table.\n"
after Ctrl+Y                       "# Table page\n\n| Task | Owner |  |\n| --- | --- | --- |\n| alpha | Bo\\|b | x |\n| beta | \"two |  |\n| lines\" | y   |  |\n| gamma | **c** |  |\n\nAfter table.\n"
## Sphinx reading of a figure path with a space
# T

:::{figure} my green.png
:alt: g

cap
:::
index.md:3: WARNING: image file not readable: mygreen.png [image.not_readable]
<img alt="g" src="mygreen.png" />
```
