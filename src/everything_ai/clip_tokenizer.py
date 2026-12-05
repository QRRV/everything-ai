# SPDX-FileCopyrightText: 2026 Everything AI contributors
# SPDX-License-Identifier: MIT
"""The tokenizer of CLIP's text encoder, as Stable Diffusion 1.5 uses it, written out so that nothing beyond `regex`
(which tiktoken already needs) is needed. The course ships its two files, vocab.json and merges.txt, the tokenizer
of openai/clip-vit-large-patch14 (MIT) as the tokenizer folder of Stable Diffusion 1.5 holds it, in
data/clip-tokenizer/ (data/README.md says where they come from), so that a lesson can count the tokens of a prompt
without downloading the model.

It is byte-level BPE, as GPT-2's, with three differences: the text is cleaned and lowercased first, the end of every
word is marked inside its last token (`</w>`), and a word never carries the space in front of it. The text encoder
reads at most 77 tokens: a start token, 75 tokens of the prompt and an end token; the rest of the prompt is lost, and
a short prompt is filled up with end tokens. tests/test_clip_tokenizer.py holds the tokens of Hugging Face's own
CLIPTokenizer for a set of prompts."""
import functools
import gzip
import json
import unicodedata

import regex

from everything_ai import paths

FOLDER = paths.ROOT / "data" / "clip-tokenizer"
START, END = "<|startoftext|>", "<|endoftext|>"
CONTEXT = 77            # tokens the text encoder reads, start and end token included
MERGES = 49152 - 256 - 2   # merges CLIP learned: its vocabulary minus the 256 bytes and the two special tokens
# How CLIP splits a text into words before BPE: the special tokens, English endings, letters, single digits, and runs
# of other signs (CLIP's own simple_tokenizer.py)
PATTERN = regex.compile(r"""<\|startoftext\|>|<\|endoftext\|>|'s|'t|'re|'ve|'m|'ll|'d|[\p{L}]+|[\p{N}]"""
                        r"""|[^\s\p{L}\p{N}]+""", regex.IGNORECASE)


def _byte_alphabet() -> dict:
    """GPT-2's alphabet: every byte as a printable character; the bytes without one get chr(256), chr(257), ..."""
    printable = list(range(ord("!"), ord("~") + 1)) + list(range(ord("¡"), ord("¬") + 1)) \
        + list(range(ord("®"), ord("ÿ") + 1))
    chars, extra = {}, 0
    for b in range(256):
        if b in printable:
            chars[b] = chr(b)
        else:
            chars[b] = chr(256 + extra)
            extra += 1
    return chars


def _read(name: str) -> str:
    with gzip.open(FOLDER / f"{name}.gz", "rt", encoding="utf-8") as f:
        return f.read()


def clean(text: str) -> str:
    """The text as CLIP reads it: one space between words, lowercase (as Hugging Face's CLIPTokenizer does without
    the package ftfy, which the course does not use)."""
    return " ".join(unicodedata.normalize("NFC", text).split()).lower()


class Tokenizer:
    """CLIP's tokenizer: `pieces` cuts a prompt into tokens, `encode` gives their numbers, and `ids` the 77 numbers the
    text encoder reads."""

    def __init__(self, vocab: dict, merges: list[str]):
        self.vocab = vocab
        self.names = {i: t for t, i in vocab.items()}
        self.ranks = {tuple(line.split()): i for i, line in enumerate(merges[:MERGES])}
        self.bytes = _byte_alphabet()
        self.start, self.end = vocab[START], vocab[END]

    @functools.lru_cache(maxsize=20_000)
    def bpe(self, word: str) -> tuple[str, ...]:
        """A word (in the byte alphabet) as tokens: the pair that was learned first is merged, again and again."""
        if word in (START, END):
            return (word,)
        parts = list(word[:-1]) + [word[-1] + "</w>"]
        while len(parts) > 1:
            pairs = {(a, b) for a, b in zip(parts, parts[1:])}
            best = min(pairs, key=lambda pair: self.ranks.get(pair, float("inf")))
            if best not in self.ranks:
                break
            merged, i = [], 0
            while i < len(parts):
                if i < len(parts) - 1 and (parts[i], parts[i + 1]) == best:
                    merged.append(parts[i] + parts[i + 1])
                    i += 2
                else:
                    merged.append(parts[i])
                    i += 1
            parts = merged
        return tuple(parts)

    def pieces(self, text: str) -> list[str]:
        """The tokens of a text, as strings such as "light</w>", without the start and end token."""
        out = []
        for word in PATTERN.findall(clean(text)):
            out += self.bpe("".join(self.bytes[b] for b in word.encode("utf-8")))
        return out

    def encode(self, text: str) -> list[int]:
        """The numbers of the tokens of a text, without the start and end token."""
        return [self.vocab[p] for p in self.pieces(text)]

    def ids(self, text: str) -> list[int]:
        """The 77 numbers the text encoder reads: the start token, at most 75 tokens of the text, the end token, and
        end tokens up to 77."""
        body = self.encode(text)[:CONTEXT - 2]
        out = [self.start] + body + [self.end]
        return out + [self.end] * (CONTEXT - len(out))

    def count(self, text: str) -> int:
        """How many tokens a text has, without the start and end token: more than 75 and the rest is lost."""
        return len(self.encode(text))

    def word(self, token: int) -> str:
        """A token as readable text: "light</w>" becomes "light "."""
        piece = self.names[token]
        back = {c: b for b, c in self.bytes.items()}
        raw = bytes(back[c] for c in piece.replace("</w>", "") if c in back)
        return raw.decode("utf-8", errors="replace") + (" " if piece.endswith("</w>") else "")


@functools.cache
def tokenizer() -> Tokenizer:
    """CLIP's tokenizer, from the course's copy of its files."""
    return Tokenizer(json.loads(_read("vocab.json")), _read("merges.txt").splitlines()[1:])
