# CR-724: bypasses taken out of the diff in round 4

The check before the PlantUML JAR does not see these forms. Each text below was run on the final code
(`work/scratch/bypasses.cjs`): all 53 pass, and all pass on origin/main too, so none is a new gap.

- Expected, for every text: refused before PlantUML starts, because PlantUML reads a file outside the workspace folder.
- Actual, for every text: accepted (`findEscapingPlantUmlInclude` returns nothing), so PlantUML starts.
- The behaviour of PlantUML is read from its source (1.2026.8) in rounds 2 and 3; it was not run against a JAR.
- `outside.*` lies next to the workspace folder. `<U+XXXX>` and `<TAB>` stand for that character.

## 1. Parameters and inner loops of a procedure, a function or a loop

PlantUML replaces the parameter or the loop word in the body. The first case is the blocker of the round 3 review: the inner `!endfor` or `!endwhile` ended the whole body.

```text
!procedure p(a)
!foreach $i in []
!endfor
!include a/outside.puml
!endprocedure
p("..")
```

```text
!procedure p(a)
!while %false()
!endwhile
!include a/outside.puml
!endprocedure
p("..")
```

```text
!procedure image(file)
sprite $logo file
!endprocedure
image(../outside.png)
```

```text
!function f(a)
!$d = %load_json("a/outside.json")
!return $d
!endfunction
!$x = f("..")
```

```text
!foreach UP in [".."]
!include UP/outside.puml
!endfor
```

```text
!define IMAGE(file) <img:file>
IMAGE(../outside.png)
```

```text
!definelong IMAGE(file)
<img:file>
!enddefinelong
IMAGE(../outside.png)
```

## 2. A word defined after the line that uses it

The body of a procedure or a loop is read again when it runs, with the later definitions.

```text
!procedure $p()
!include UP/outside.puml
!endprocedure
!define UP ..
$p()
```

```text
!procedure $p()
!foreach $i in []
!endfor
!include UP/outside.puml
!endprocedure
!define UP ..
$p()
```

```text
!while $go
A -> B : <img:UP/outside.png>
!define UP ..
!endwhile
```

```text
!include procedures.puml
!define UP ..
$p()
```

with `procedures.puml` in the workspace:

```text
!procedure $p()
!include UP/outside.puml
!endprocedure
```

## 3. A definition that does not apply

The check replaces the word although PlantUML does not: the branch is not taken, or `!undef` removed it.

```text
!ifdef NEVER
!define A a/b
!endif
!include A/../../outside.puml
```

```text
!define A a/b
!undef A
!include A/../../outside.puml
```

## 4. A word set in another way than `!define NAME text`

PlantUML replaces these words too.

```text
!UP = ".."
!include UP/outside.puml
```

```text
!global UP = ".."
!include UP/outside.puml
```

```text
%set_variable_value("UP", "..")
!include UP/outside.puml
```

```text
!function UP()
!return ".."
!endfunction
!include UP()/outside.puml
```

## 5. Names and joins of words

`!define` with no space before its text, a name with a letter outside ASCII, and `##` that joins words.

```text
!define UP..
!include UP/outside.puml
```

```text
!define Hé ..
!include Hé/outside.puml
```

```text
!define 😀 ..
!include 😀/outside.puml
```

```text
!define UP ..
!include ##UP##/outside.puml
```

```text
!define A .
!include A##A/outside.puml
```

## 6. A tag, a sprite or a `~` that comes from a word

The check looks for the tag in the text as written, and replaces words in the path only.

```text
!define T img
A -> B : <T:../outside.png>
```

```text
!define S sprite
S $logo ../outside.png
```

```text
!define P a~/b/../..
A -> B : <img:P/outside.png>
```

## 7. An image tag or a line built from variables or functions

Known limit of round 3 as well.

```text
!$t = "<img:../outside"
A -> B : $t.png>
```

```text
!$p = ".."
!$c = "sprite $logo " + $p + "/outside.png"
$c
```

## 8. `%load_json` called through its name

The call is indirect: only `%load_json(` is searched.

```text
!$data = %call_user_func("%load_json", "../outside.json")
```

```text
!$data = %invoke_user_func("%load_json", "../outside.json")
```

## 9. A line break made by PlantUML before a `sprite`

`%breakline()` and the character U+E103 start a new line.

```text
x%breakline()sprite $logo ../outside.png
```

```text
x<U+E103>sprite $logo ../outside.png
```

## 10. `<style file=...>`

PlantUML reads the style file.

```text
<style file=../outside.png>
```

```text
  <STYLE file = "../outside.png">  
```

```text
x%breakline( )<style file=../outside.png>
```

## 11. A theme name with a space

PlantUML cuts the line at its first ` from `.

```text
!theme x y from ../..
```

```text
!theme x y z FROM ../..
```

```text
!define UP ..
!theme x y from UP
```

## 12. A theme with no folder

PlantUML looks for the file next to the diagram after its own themes; the included file is not followed either.

```text
!theme x/../../../outside
```

```text
!theme mine
```

with `puml-theme-mine.puml` in the workspace:

```text
!include ../outside.puml
```

## 13. A comment line inside a continued image tag, or a comment mark inside a path

PlantUML skips the comment lines between a line and its continuation, and removes only the comment that starts a line.

```text
@startuml
/' note '/ !include a/'/../../../outside.puml'/b
@enduml
```

```text
@startuml
A -> B : <img:sub/..\
' a comment
/../outside.png>
@enduml
```

## 14. A directive after a prefix that PlantUML removes

The text before `@startuml` is removed from every line; `@append` and `@a` add a line.

```text
// @startuml
// !include ../outside.puml
// @enduml
```

```text
 * @startuml
 * !include ../outside.puml
 * @enduml
```

```text
<b></b> @startuml
<b></b> !include ../outside.puml
@enduml
```

```text
# \startuml
# A -> B : x
# !include sub/../../outside.puml
# \enduml
```

```text
@startuml
@pause
@append !include ../outside.puml
@unpause
@enduml
```

```text
@startuml
!exit
// @a !include ../outside.puml
@enduml
```

```text
@startuml
@pause
// @unpause
// !include ../outside.puml
@enduml
```

## 15. A control character before a directive

PlantUML drops it. A byte order mark is refused already.

```text
<U+0001>!include ../outside.puml
```

## 16. The `!` of `!import`

`!import` has no selector: for PlantUML the `!` is part of the folder name.

```text
!import a!b/../../outside.puml
```

## 17. An en dash in a name

PlantUML reads it as a hyphen, so it opens another file than the one the check follows.

```text
!include a<U+2013>b.puml
```

with `a-b.puml` in the workspace:

```text
!include ../outside.puml
```

## 18. Private-use characters written in an image path

PlantUML uses U+E02E and U+E121 for itself and turns them back into `.`.

```text
A -> B : <img:.<U+E121>./outside.png>
```

```text
A -> B : <img:<U+E02E><U+E02E>/outside.png>
```

## Taken out, still refused

Round 3 had code for these 14 texts too. origin/main and the final code refuse them, in most cases because
another reading of the line leaves the folder. They are no gap.

```text
!define LOGO <img:../outside.png>
A -> B : LOGO
```

```text
!theme x<TAB>from ../..
```

```text
!theme x from ../.. from sub
```

```text
!include sub/user.puml
```

with `sub/user.puml` in the workspace:

```text
!theme low from deep/er
```

with `sub/deep/er/puml-theme-low.puml` in the workspace:

```text
!include ../../inside.puml
```

```text
@startuml
!include sub/..\
' a comment
/../outside.puml
@enduml
```

```text
@startuml
!include sub/..\
/' a long
comment '/
/../outside.puml
@enduml
```

```text
@startuml
!include sub/..\
/'/
/../outside.puml
@enduml
```

```text
@startuml
!include ../outside.puml/'''note'''/
@enduml
```

```text
@startuml
!include sub/..\
' a
<U+00A0>'x/../../../outside.puml
@enduml
```

```text
@startuml
!include ../\
@@@format png
outside.puml
@enduml
```

```text
<U+FEFF>!include ../outside.puml
```

```text
!import a!b/../../outside.puml!c
```

```text
A -> B : <img:a<U+E02F>b/../../outside.png>
```

```text
A -> B : <img:..<U+E110>outside.png>
```
