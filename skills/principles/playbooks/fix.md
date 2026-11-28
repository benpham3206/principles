### Fix a fault

For a defect in code, a part, a document, or a process.

1. Reproduce it on the real surface, the way the person met it. Record the exact steps and the output.
2. If it does not reproduce, change nothing yet. Investigate within bounds: logs, the code path, the differences between environments. Record the competing explanations and the next check that separates them. Stop when progress needs access, authority, or information you lack.
3. Write a check that fails because of the fault. Watch it fail. It lands before the fix.
4. Trace the first state that should not exist and its cause (`principles-lessons`). For code, find the broken contract (`principles-code`). When two fixes that share one premise fail, write the premise down and test it directly.
5. Fix it there with the smallest change. A guard is a fix only when the state it handles is legitimate.
6. Watch the check pass, then repeat the reproduction on the real surface.
7. Search for siblings: other callers, parts, or pages with the same cause.
8. Add the fault to `failures.md` as a dated gate.

**Reply:** what was broken; the first wrong state and its cause; the fix; the failing-then-passing output, pasted; the siblings found; what is not checked.
