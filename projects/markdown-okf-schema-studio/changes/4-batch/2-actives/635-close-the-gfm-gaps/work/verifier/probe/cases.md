# Probe

Mail ana@example.com, then mailto:bob@example.com and xmpp:carol@example.com/room and www.example.org/guide here.

Not a link: lodash@4.17.21 and name@host- and a@b_.

An @ in a URL: https://user@example.com/path stays one link.

Struck: ~one~ and ~~two~~ and a ~~~three~~~ run here.

Mismatch one: ~x~~ here.

Mismatch two: ~~y~ here.

Tags: <title>T</title> <textarea>A</textarea> <style>p{color:red}</style> <xmp>X</xmp> <iframe src="https://example.com/x"></iframe> <noembed>N</noembed> <noframes>F</noframes> <script src="x.js">alert(1)</script> <plaintext> mixed <ScRiPt>Z</ScRiPt> end.

Still removed: <object data="x"></object> and <embed src="x"> and <img src="a.png" onerror="alert(1)"> done.

`ana@example.com in code` and [ana@example.com](https://example.org) link text.
