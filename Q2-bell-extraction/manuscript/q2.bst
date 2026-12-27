% Q2 numbered bibliography. Keep the supplied initials, spacing and title case.
ENTRY { author title journal volume year pages url eprint note pagecomma } {} {}
INTEGERS { i left }
STRINGS { names }
FUNCTION {article} {}
FUNCTION {misc} {}
FUNCTION {start} {
  "\begin{thebibliography}{99}\raggedright" write$ newline$
  "\setlength{\itemsep}{2pt}\setlength{\parskip}{0pt}" write$ newline$
}
FUNCTION {entry} {
  "\bibitem{" cite$ * "} " * write$
  author 'names := author num.names$ 'left :=
  { left #2 > }
  { #1 'i :=
    { names i #5 substring$ " and " = { #0 } { i names text.length$ #40 + < } if$ }
    { i #1 + 'i := } while$
    names #1 i #1 - substring$ write$ ", " write$
    names i #5 + global.max$ substring$ 'names :=
    left #1 - 'left :=
  } while$
  names write$ ", " write$
  url empty$ 'skip$ { "\href{" url * "}{" * write$ } if$
  "\emph{" title * "}" * write$
  url empty$ 'skip$ { "}" write$ } if$
  journal empty$ 'skip$
    { ", " journal * " \textbf{" * volume * "} (" * year * ")" * write$
      pagecomma empty$ 'skip$ { "," write$ } if$
      " " pages * write$ } if$
  eprint empty$ 'skip$ { ", \arx{" eprint * "}" * write$ } if$
  note empty$ 'skip$ { ", " note * write$ } if$
  "." write$ newline$
}
FUNCTION {finish} { "\end{thebibliography}" write$ newline$ }
READ
EXECUTE {start}
ITERATE {entry}
EXECUTE {finish}
