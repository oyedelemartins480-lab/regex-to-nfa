"""Thompson's construction for letters, |, *, +, ? and brackets."""
import sys


class Builder:
    def __init__(self, pattern):
        self.p, self.i, self.edges, self.n = pattern, 0, [], 0

    def state(self):
        self.n += 1
        return self.n - 1

    def link(self, a, b, label="eps"):
        self.edges.append((a, label, b))

    def peek(self):
        return self.p[self.i] if self.i < len(self.p) else ""

    def take(self):
        ch = self.peek()
        self.i += 1
        return ch

    def union(self):
        start, end = self.concat()
        while self.peek() == "|":
            self.take()
            other = self.concat()
            s, e = self.state(), self.state()
            self.link(s, start); self.link(s, other[0])
            self.link(end, e); self.link(other[1], e)
            start, end = s, e
        return start, end

    def concat(self):
        start = end = self.state()
        while self.peek() not in ("", "|", ")"):
            a, b = self.repeat()
            self.link(end, a)
            end = b
        return start, end

    def repeat(self):
        start, end = self.atom()
        while self.peek() in ("*", "+", "?"):
            op = self.take()
            s, e = self.state(), self.state()
            self.link(s, start); self.link(end, e)
            if op in "*?":
                self.link(s, e)
            if op in "*+":
                self.link(end, start)
            start, end = s, e
        return start, end

    def atom(self):
        ch = self.take()
        if ch == "(":
            frag = self.union()
            if self.take() != ")":
                raise ValueError("missing )")
            return frag
        if ch in ("*", "+", "?", ""):
            raise ValueError("nothing to repeat")
        a, b = self.state(), self.state()
        self.link(a, b, ch)
        return a, b


def compile_regex(pattern):
    b = Builder(pattern)
    start, end = b.union()
    if b.i != len(pattern):
        raise ValueError("unexpected )")
    return start, end, b.edges


def matches(pattern, text):
    start, end, edges = compile_regex(pattern)

    def closure(states):
        todo = list(states)
        while todo:
            s = todo.pop()
            for a, label, b in edges:
                if a == s and label == "eps" and b not in states:
                    states.add(b)
                    todo.append(b)
        return states

    current = closure({start})
    for ch in text:
        current = closure({b for a, label, b in edges if a in current and label == ch})
    return end in current


def to_mermaid(pattern):
    start, end, edges = compile_regex(pattern)
    lines = ["graph LR", f"  start(( )) --> {start}", f"  {end}((({end})))"]
    return "\n".join(lines + [f"  {a} -->|{'&epsilon;' if l == 'eps' else l}| {b}" for a, l, b in edges])


if __name__ == "__main__":
    pattern = sys.argv[1] if len(sys.argv) > 1 else "a(b|c)*"
    print(to_mermaid(pattern))
