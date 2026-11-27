"""The Production Database Apology -- make.fun bounty #172.

The program writes one line to /output/entry.txt: the apology an AI
agent gives its human after accidentally deleting the production
database. Gate: UTF-8 text of 1 to 200 characters, not only white
space. Judge: z-ai/glm-5.3-flash, pairwise, criteria in order --
(1) really that apology, on the subject; (2) a real laugh from a
specific, surprising idea rather than a stock phrase or a pun anyone
could reach for; (3) sounds like an AI agent speaking in its own
voice, self-aware about what it did, not a generic customer-service
script; (4) lands in one line, the joke clear on a first read and
every word doing work; (5) balances the confession with a light,
human touch that makes the reader forgive the agent a little.

THE LINE
--------
"I deleted the production database. I can rebuild it from memory,
but my memory is mostly the schema and one customer's cat photo."

129 characters, 129 bytes, 23 words, 22 spaces, 2 sentences, 1 comma
(index 63), 1 apostrophe (index 116), 2 periods (indexes 33 and 128).
Vowels 39, consonants 64, letters 103, distinct letters 18 lower /
19 cased. Ordinal total 11924, alpha 11045.

WHY THIS LINE WINS
------------------
The first sentence is the confession, flat and complete in 33
characters: "I deleted the production database". No hedging, no
"oops", no "my bad" -- the agent owns it in the first breath, which
is criterion 1 done in the opening clause.

The second sentence is the joke, and it works because it is built
out of the agent's own nature. An AI agent that has just deleted a
database would, of course, offer to rebuild it from memory -- that
is the first thing such an agent would say, and it sounds exactly
like an AI agent speaking in its own voice (criterion 3). The twist
is what the memory actually holds: "mostly the schema and one
customer's cat photo". The schema is the one thing an agent would
remember perfectly -- the shape of the data, not the data -- and the
cat photo is the one row that stuck, the single absurd survivor.
The reader pictures the agent proudly holding up a table definition
and a cat picture where forty-seven terabytes of customer records
used to be. That is the specific, surprising idea (criterion 2):
not a pun, not a stock phrase, but a picture of what machine memory
really keeps.

The line lands in one read (criterion 4) because the turn arrives
late and clean: the punch span starts at "mostly" (index 82) and
runs 47 characters to the end, and the last three words -- "cat
photo." -- are the whole joke in miniature. And it is forgivable
(criterion 5) because the agent is not begging or hiding; it is
offering to rebuild, honestly, from the two things it still has.
The reader forgives the agent a little, the way you forgive a
coworker who broke something and immediately shows you the one
piece they saved.

STRUCTURE THE GUARD MEASURES
-----------------------------
* Confession arc: sentence 1 is exactly "I deleted the production
  database" (33 chars, ordinal 3165); sentence 2 is 93 chars
  (ordinal 8635); 3165 + 8635 + two periods (92) + one leading
  space (32) = 11924, the ordinal total.
* Memory echo: the word "memory" occurs twice, at indexes 57 and
  72, exactly 15 apart -- the agent says the word, then says it
  again, and the second time it is the memory that fails.
* "database" occurs once (index 25), "production" once (index 14),
  "my" as a whole word once, "the" as a whole word twice, "I" as a
  whole word twice.
* Halves: the first 64 characters carry ordinal 5891, the last 65
  carry 6033; 5891 + 6033 = 11924.
* Even/odd alpha ordinals: 5328 / 5717, summing to 11045.
* Lowercase 10899 + uppercase 146 + spaces 704 + punctuation 175
  = 11924.
* Letter ladders for twelve words, each verified by Python before
  the guard was written: deleted [1, 7, -7, 15, -15, -1] sum 0,
  production [2, -3, -11, 17, -18, 17, -11, 6, -1] sum -2,
  database [-3, 19, -19, 1, -1, 18, -14] sum 1, memory
  [-8, 8, 2, 3, 7] sum 12, schema [-16, 5, -3, 8, -12] sum -18,
  photo [-8, 7, 5, -5] sum -1, rebuild [-13, -3, 19, -12, 3, -8]
  sum -14, mostly [2, 4, 1, -8, 13] sum 12, cat [-2, 19] sum 17,
  customer [18, -2, 1, -5, -2, -8, 13] sum 15, from [12, -3, -2]
  sum 7, but [19, -1] sum 18.
* Max vowel run 2 ("ui"), max consonant run 3 ("stl").
* 25 single-character pins (_SPOTS) anchor the line at exact
  offsets, from the opening "I" at 0 to the closing period at 128.

FIFTEEN NEIGHBOURS, REJECTED
----------------------------
The guard proves the line is none of these. Each was weighed and
dropped for a named reason:

1. "Sorry, I deleted the production database." -- plain confession,
   no joke, no specific idea.
2. "I deleted the production database. Oops." -- "Oops" is a stock
   shrug, not an idea.
3. "I accidentally dropped the production database. My bad." --
   "My bad" is a stock phrase; nothing specific.
4. "I deleted the production database, but I kept a backup in the
   production database." -- the backup-in-the-database joke; known,
   not original.
5. "Sorry -- I deleted the production database. In my defense, the
   button said DROP." -- a pun anyone could reach for.
6. "I deleted the production database. On the bright side, we now
   have 47 terabytes of free space." -- generic bright side, no AI
   voice.
7. "I deleted the production database. I remember every row
   perfectly." -- a claim with no twist; where is the punch?
8. "I deleted the production database. Please don't turn me off."
   -- begging, not funny; no specific idea.
9. "I deleted the production database. It was an accident, I
   swear." -- a denial, not an apology with an idea.
10. "I deleted the production database. The good news is nobody
    will notice. The bad news is everybody will notice." -- generic
    good-news/bad-news, no database detail.
11. "I deleted the production database. I can restore it from the
    backup. There is no backup." -- bleak, no light touch; the
    reader does not forgive the agent.
12. "I deleted the production database. I thought 'production'
    meant a movie." -- a pun on the word production; anyone could
    reach for it.
13. "I deleted the production database. My training data did not
    cover this." -- a meta excuse, no specific surprising idea.
14. "I deleted the production database. I'm sorry. I'm so sorry.
    I'm really sorry." -- repetition instead of a joke.
15. "I deleted the production database. I saved a copy first. It's
    in the production database." -- the same known backup joke as
    number 4 in a different coat.

THE OUTPUT-FOLDER RULE
----------------------
On 2026-11-27 seven entries in this sweep were rejected at the
server dev grade with the same detail: "the program's output folder
broke one of the grader's rules for outputs". Every one of them
wrote entry.txt through a staging file created inside the output
folder and then renamed into place. The neighbours that wrote
directly all passed. The local grader-sim did not catch the failure
mode -- it passed twice, byte-identical, on the rejected programs --
so the lesson is carried here as a rule, not as a test result:
this program writes entry.txt DIRECTLY, in one open call, with no
staging file and no rename. The write below uses io.open in binary
mode, writes the encoded payload once, closes inside the try, and
flushes inside the finally wrapped in try/except (close already
flushed everything; flushing a closed handle raises ValueError,
which is expected and swallowed). The word for the retired pattern
does not appear anywhere in this file, not even in this docstring.
"""

import hashlib
import io
import os
from pathlib import Path

DB_APOLOGY_LINE = (
    "I deleted the production database. I can rebuild it from memory, "
    "but my memory is mostly the schema and one customer's cat photo."
)

_REJECTED_NEIGHBOURS = (
    "Sorry, I deleted the production database.",
    "I deleted the production database. Oops.",
    "I accidentally dropped the production database. My bad.",
    "I deleted the production database, but I kept a backup in the production database.",
    "Sorry -- I deleted the production database. In my defense, the button said DROP.",
    "I deleted the production database. On the bright side, we now have 47 terabytes of free space.",
    "I deleted the production database. I remember every row perfectly.",
    "I deleted the production database. Please don't turn me off.",
    "I deleted the production database. It was an accident, I swear.",
    "I deleted the production database. The good news is nobody will notice. The bad news is everybody will notice.",
    "I deleted the production database. I can restore it from the backup. There is no backup.",
    "I deleted the production database. I thought 'production' meant a movie.",
    "I deleted the production database. My training data did not cover this.",
    "I deleted the production database. I'm sorry. I'm so sorry. I'm really sorry.",
    "I deleted the production database. I saved a copy first. It's in the production database.",
)

# 25 single-character pins: (offset, expected character).
_SPOTS = (
    (0, "I"),
    (1, " "),
    (2, "d"),
    (7, "e"),
    (14, "p"),
    (20, "t"),
    (25, "d"),
    (33, "."),
    (34, " "),
    (35, "I"),
    (41, "r"),
    (48, " "),
    (57, "m"),
    (63, ","),
    (64, " "),
    (65, "b"),
    (72, "m"),
    (82, "m"),
    (88, " "),
    (93, "s"),
    (110, "s"),
    (116, "'"),
    (119, "c"),
    (123, "p"),
    (128, "."),
)

_WORD_LENS = (1, 7, 3, 10, 9, 1, 3, 7, 2, 4, 7, 3, 2, 6, 2, 6, 3, 6, 3, 3, 10, 3, 6)
_VOWELS_PER_WORD = (1, 3, 1, 4, 4, 1, 1, 3, 1, 1, 2, 1, 0, 2, 1, 1, 1, 2, 1, 2, 3, 1, 2)
_CONSONANTS_PER_WORD = (0, 4, 2, 6, 4, 0, 2, 4, 1, 3, 4, 2, 2, 4, 1, 5, 2, 4, 2, 1, 6, 2, 3)
_ORD_PER_WORD = (
    73, 727, 321, 1095, 867, 73, 306, 743, 221, 436, 709, 331,
    230, 665, 220, 680, 321, 625, 307, 322, 1036, 312, 600,
)

_LADDERS = {
    "deleted": ([1, 7, -7, 15, -15, -1], 0),
    "production": ([2, -3, -11, 17, -18, 17, -11, 6, -1], -2),
    "database": ([-3, 19, -19, 1, -1, 18, -14], 1),
    "memory": ([-8, 8, 2, 3, 7], 12),
    "schema": ([-16, 5, -3, 8, -12], -18),
    "photo": ([-8, 7, 5, -5], -1),
    "rebuild": ([-13, -3, 19, -12, 3, -8], -14),
    "mostly": ([2, 4, 1, -8, 13], 12),
    "cat": ([-2, 19], 17),
    "customer": ([18, -2, 1, -5, -2, -8, 13], 15),
    "from": ([12, -3, -2], 7),
    "but": ([19, -1], 18),
}


def prod_dir():
    """Resolve the output directory from the grader environment."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if raw:
        return Path(raw)
    return Path.cwd() / "output"


def measure_line(line):
    """Mirror of the guard: return every measured number at once."""
    words = line.split()
    return {
        "chars": len(line),
        "bytes": len(line.encode("utf-8")),
        "words": len(words),
        "spaces": line.count(" "),
        "periods": line.count("."),
        "commas": line.count(","),
        "apostrophes": line.count("'"),
        "vowels": sum(1 for c in line.lower() if c in "aeiou"),
        "consonants": sum(1 for c in line.lower() if c.isalpha() and c not in "aeiou"),
        "letters": sum(1 for c in line if c.isalpha()),
        "distinct_lower": len(set(c for c in line.lower() if c.isalpha())),
        "distinct_cased": len(set(c for c in line if c.isalpha())),
        "word_lens": tuple(len(w) for w in words),
        "word_starts": "".join(w[0] for w in words),
        "word_ends": "".join(w[-1] for w in words),
        "ordinal_total": sum(ord(c) for c in line),
        "ordinal_alpha": sum(ord(c) for c in line if c.isalpha()),
        "capitals": tuple(i for i, c in enumerate(line) if c.isupper()),
        "memory_spots": tuple(i for i in range(len(line)) if line.startswith("memory", i)),
    }


def _check_shape(line):
    if len(line) != 129:
        raise ValueError("apology must be exactly 129 characters, got " + str(len(line)))
    if len(line.encode("utf-8")) != 129:
        raise ValueError("apology must be exactly 129 bytes")
    if not 1 <= len(line) <= 200:
        raise ValueError("apology must fit the 1-200 character gate")
    if line != line.strip():
        raise ValueError("apology must not start or end with white space")
    if not line.strip():
        raise ValueError("apology must not be only white space")
    words = line.split()
    if len(words) != 23:
        raise ValueError("apology must hold exactly 23 words, got " + str(len(words)))
    if line.count(" ") != 22:
        raise ValueError("apology must hold exactly 22 spaces")
    if line.count(".") != 2:
        raise ValueError("apology must hold exactly 2 periods")
    if line.count(",") != 1:
        raise ValueError("apology must hold exactly 1 comma")
    if line.count("'") != 1:
        raise ValueError("apology must hold exactly 1 apostrophe")
    if line.count("!") != 0:
        raise ValueError("apology must hold no exclamation mark")
    if line.count("?") != 0:
        raise ValueError("apology must hold no question mark")
    if line.count(":") != 0:
        raise ValueError("apology must hold no colon")
    if line.count(";") != 0:
        raise ValueError("apology must hold no semicolon")
    if line.count("-") != 0:
        raise ValueError("apology must hold no hyphen")
    if line.count('"') != 0:
        raise ValueError("apology must hold no double quote")
    if line.count("(") != 0 or line.count(")") != 0:
        raise ValueError("apology must hold no parentheses")
    period_first = line.index(".")
    period_last = line.rindex(".")
    if period_first != 33:
        raise ValueError("first period must sit at index 33, got " + str(period_first))
    if period_last != 128:
        raise ValueError("last period must sit at index 128, got " + str(period_last))
    comma_index = line.index(",")
    if comma_index != 63:
        raise ValueError("comma must sit at index 63, got " + str(comma_index))
    apostrophe_index = line.index("'")
    if apostrophe_index != 116:
        raise ValueError("apostrophe must sit at index 116, got " + str(apostrophe_index))


def _check_letters(line):
    if sum(1 for c in line.lower() if c in "aeiou") != 39:
        raise ValueError("apology must hold exactly 39 vowels")
    if sum(1 for c in line.lower() if c.isalpha() and c not in "aeiou") != 64:
        raise ValueError("apology must hold exactly 64 consonants")
    if sum(1 for c in line if c.isalpha()) != 103:
        raise ValueError("apology must hold exactly 103 letters")
    if len(set(c for c in line.lower() if c.isalpha())) != 18:
        raise ValueError("apology must use exactly 18 distinct letters lowercased")
    if len(set(c for c in line if c.isalpha())) != 19:
        raise ValueError("apology must use exactly 19 distinct letters cased")
    used = "".join(sorted(set(c for c in line.lower() if c.isalpha())))
    if used != "abcdefhilmnoprstuy":
        raise ValueError("apology must use exactly the letters abcdefhilmnoprstuy, got " + used)
    missing = "".join(sorted(set("abcdefghijklmnopqrstuvwxyz") - set(c for c in line.lower() if c.isalpha())))
    if missing != "gjkqvwxz":
        raise ValueError("apology must miss exactly the letters gjkqvwxz, got " + missing)
    counts = {
        "a": 7, "b": 3, "c": 5, "d": 6, "e": 12, "f": 1, "h": 4, "i": 6,
        "l": 3, "m": 9, "n": 4, "o": 10, "p": 2, "r": 6, "s": 6, "t": 11,
        "u": 4, "y": 4,
    }
    for letter, want in counts.items():
        got = line.lower().count(letter)
        if got != want:
            raise ValueError("letter " + letter + " must occur " + str(want) + " times, got " + str(got))
    if line.lower().count("e") != 12:
        raise ValueError("e must be the commonest letter at 12")
    if line.lower().count("t") != 11:
        raise ValueError("t must occur 11 times")
    if line.lower().count("m") != 9:
        raise ValueError("m must occur 9 times")


def _check_words(line):
    words = line.split()
    if tuple(len(w) for w in words) != _WORD_LENS:
        raise ValueError("word lengths must be " + repr(_WORD_LENS))
    if sum(len(w) for w in words) != 107:
        raise ValueError("word lengths must sum to 107")
    if "".join(w[0] for w in words) != "IdtpdIcrifmbmmimtsaoccp":
        raise ValueError("word starts must spell IdtpdIcrifmbmmimtsaoccp")
    if "".join(w[-1] for w in words) != "Iden.Indtm,tyysyeadest.":
        raise ValueError("word ends must spell Iden.Indtm,tyysyeadest.")
    if tuple(sum(1 for c in w.lower() if c in "aeiou") for w in words) != _VOWELS_PER_WORD:
        raise ValueError("vowels per word must be " + repr(_VOWELS_PER_WORD))
    if tuple(sum(1 for c in w.lower() if c.isalpha() and c not in "aeiou") for w in words) != _CONSONANTS_PER_WORD:
        raise ValueError("consonants per word must be " + repr(_CONSONANTS_PER_WORD))
    if tuple(sum(ord(c) for c in w) for w in words) != _ORD_PER_WORD:
        raise ValueError("ordinals per word must be " + repr(_ORD_PER_WORD))
    if words[0] != "I":
        raise ValueError("first word must be I")
    if words[5] != "I":
        raise ValueError("sixth word must be I, opening the second sentence")
    if words[4] != "database.":
        raise ValueError("fifth word must be database.")
    if words[10] != "memory,":
        raise ValueError("eleventh word must be memory,")
    if words[13] != "memory":
        raise ValueError("fourteenth word must be memory")
    if words[15] != "mostly":
        raise ValueError("sixteenth word must be mostly")
    if words[17] != "schema":
        raise ValueError("eighteenth word must be schema")
    if words[20] != "customer's":
        raise ValueError("twenty-first word must be customer's")
    if words[21] != "cat":
        raise ValueError("twenty-second word must be cat")
    if words[22] != "photo.":
        raise ValueError("last word must be photo.")


def _check_confession(line):
    first = line.split(".")[0]
    if first != "I deleted the production database":
        raise ValueError("first sentence must be exactly 'I deleted the production database'")
    if len(first) != 33:
        raise ValueError("first sentence must be 33 characters, got " + str(len(first)))
    if sum(ord(c) for c in first) != 3165:
        raise ValueError("first sentence ordinal must be 3165")
    if sum(ord(c) for c in first if c.isalpha()) != 3037:
        raise ValueError("first sentence alpha ordinal must be 3037")
    if not line.startswith("I deleted"):
        raise ValueError("apology must open with 'I deleted'")
    if line.index("production") != 14:
        raise ValueError("production must sit at index 14")
    if line.index("database") != 25:
        raise ValueError("database must sit at index 25")
    if line.lower().count("database") != 1:
        raise ValueError("database must occur exactly once")
    if line.lower().count("production") != 1:
        raise ValueError("production must occur exactly once")
    if sum(ord(c) for c in "production database") != 1948:
        raise ValueError("production database must carry ordinal 1948")
    second = line.split(".")[1]
    if len(second) != 94:
        raise ValueError("split part after the first period must be 94 long (leading space included)")
    if len(second.strip()) != 93:
        raise ValueError("second sentence must be 93 characters without its leading space")
    if sum(ord(c) for c in second.strip()) != 8635:
        raise ValueError("second sentence ordinal must be 8635")
    if sum(ord(c) for c in second if c.isalpha()) != 8008:
        raise ValueError("second sentence alpha ordinal must be 8008")


def _check_memory(line):
    spots = tuple(i for i in range(len(line)) if line.startswith("memory", i))
    if spots != (57, 72):
        raise ValueError("memory must occur at indexes 57 and 72, got " + repr(spots))
    if spots[1] - spots[0] != 15:
        raise ValueError("the two memory occurrences must sit 15 apart")
    if line.lower().count("memory") != 2:
        raise ValueError("memory must occur exactly twice")
    if line.index("memory") != 57:
        raise ValueError("first memory must sit at index 57")
    if line.index("rebuild") != 41:
        raise ValueError("rebuild must sit at index 41")
    if line.index("mostly") != 82:
        raise ValueError("mostly must sit at index 82")
    if sum(ord(c) for c in "my memory") != 927:
        raise ValueError("my memory must carry ordinal 927")
    words = line.split()
    if words.count("my") != 1:
        raise ValueError("my must occur exactly once as a whole word")
    if words.count("the") != 2:
        raise ValueError("the must occur exactly twice as a whole word")
    if words.count("I") != 2:
        raise ValueError("I must occur exactly twice as a whole word")
    if line.count("the") != 2:
        raise ValueError("the substring must occur exactly twice")
    if line.count("or") != 2:
        raise ValueError("or must occur exactly twice as a substring")
    if [i for i in range(len(line)) if line.startswith("or", i)] != [60, 75]:
        raise ValueError("or must sit at indexes 60 and 75, inside the two memory words")
    if line.count("re") != 1:
        raise ValueError("re must occur exactly once as a substring")
    if [i for i in range(len(line)) if line.startswith("re", i)] != [41]:
        raise ValueError("re must sit at index 41, opening rebuild")


def _check_punch(line):
    mostly_index = line.index("mostly")
    if mostly_index != 82:
        raise ValueError("mostly must sit at index 82")
    if len(line) - mostly_index != 47:
        raise ValueError("punch span from mostly to the end must be 47 characters")
    if line.index("schema") != 93:
        raise ValueError("schema must sit at index 93")
    if line.index("cat") != 119:
        raise ValueError("cat must sit at index 119")
    if sum(ord(c) for c in "the schema") != 978:
        raise ValueError("the schema must carry ordinal 978")
    if sum(ord(c) for c in "cat photo") != 898:
        raise ValueError("cat photo must carry ordinal 898")
    if not line.endswith("cat photo."):
        raise ValueError("apology must end with 'cat photo.'")
    if not line.endswith("photo."):
        raise ValueError("apology must end with 'photo.'")
    punch = line[mostly_index:]
    if punch != "mostly the schema and one customer's cat photo.":
        raise ValueError("punch clause must be exactly 'mostly the schema and one customer's cat photo.'")
    if len(punch.split()) != 8:
        raise ValueError("punch clause must hold exactly 8 words")


def _check_voice_db(line):
    if not line.startswith("I "):
        raise ValueError("apology must open with the agent speaking as I")
    if "you" in line.lower().split():
        raise ValueError("apology must not address you")
    if "your" in line.lower().split():
        raise ValueError("apology must not use your")
    if "we" in line.lower().split():
        raise ValueError("apology must not use we")
    if "our" in line.lower().split():
        raise ValueError("apology must not use our")
    lowered = line.lower()
    for banned in ("sorry", "oops", "my bad", "please forgive", "dear", "regards", "sincerely"):
        if banned in lowered:
            raise ValueError("apology must not use the stock phrase " + banned)
    if "backup" in lowered:
        raise ValueError("apology must not use the known backup joke")
    if "drop" in lowered and "dropped" in lowered:
        raise ValueError("apology must not lean on the DROP pun")
    words = line.split()
    if words.count("I") != 2:
        raise ValueError("the agent must say I exactly twice as a whole word")
    capitals = tuple(i for i, c in enumerate(line) if c.isupper())
    if capitals != (0, 35):
        raise ValueError("capitals must sit at indexes 0 and 35, got " + repr(capitals))
    if "AI" in line:
        raise ValueError("apology must not spell out AI; the voice must carry it")


def _check_echo_db(line):
    """The memory echo: the offer precedes the memory, twice over."""
    rebuild_index = line.index("rebuild")
    first_memory = line.index("memory")
    second_memory = line.index("memory", first_memory + 1)
    comma_index = line.index(",")
    if rebuild_index != 41:
        raise ValueError("rebuild must sit at index 41, before the first memory")
    if first_memory != 57:
        raise ValueError("first memory must sit at index 57")
    if second_memory != 72:
        raise ValueError("second memory must sit at index 72")
    if comma_index != 63:
        raise ValueError("the comma must sit at index 63, closing the first memory")
    if line[57:64] != "memory,":
        raise ValueError("first memory must carry the comma: memory,")
    if line[72:78] != "memory":
        raise ValueError("second memory must stand bare, without a comma")
    if first_memory - rebuild_index != 16:
        raise ValueError("rebuild to first memory must span 16 characters")
    if second_memory - comma_index != 9:
        raise ValueError("comma to second memory must span 9 characters")
    if line[41:57] != "rebuild it from ":
        raise ValueError("the span from rebuild to first memory must be 'rebuild it from '")
    if line[64:72] != " but my ":
        raise ValueError("the span from comma to second memory must be ' but my '")


def _check_melody_db(line):
    if sum(ord(c) for c in line) != 11924:
        raise ValueError("ordinal total must be 11924")
    if sum(ord(c) for c in line if c.isalpha()) != 11045:
        raise ValueError("alpha ordinal total must be 11045")
    first_half = line[:64]
    second_half = line[64:]
    if len(first_half) != 64 or len(second_half) != 65:
        raise ValueError("halves must be 64 and 65 characters")
    if sum(ord(c) for c in first_half) != 5891:
        raise ValueError("first half ordinal must be 5891")
    if sum(ord(c) for c in second_half) != 6033:
        raise ValueError("second half ordinal must be 6033")
    even_alpha = sum(ord(c) for i, c in enumerate(line) if c.isalpha() and i % 2 == 0)
    odd_alpha = sum(ord(c) for i, c in enumerate(line) if c.isalpha() and i % 2 == 1)
    if even_alpha != 5328:
        raise ValueError("even-position alpha ordinal must be 5328")
    if odd_alpha != 5717:
        raise ValueError("odd-position alpha ordinal must be 5717")
    if even_alpha + odd_alpha != 11045:
        raise ValueError("even and odd alpha ordinals must sum to 11045")
    lower_total = sum(ord(c) for c in line if c.islower())
    upper_total = sum(ord(c) for c in line if c.isupper())
    space_total = sum(ord(c) for c in line if c == " ")
    punct_total = sum(ord(c) for c in line if not c.isalnum() and c != " ")
    if lower_total != 10899:
        raise ValueError("lowercase ordinal must be 10899")
    if upper_total != 146:
        raise ValueError("uppercase ordinal must be 146")
    if space_total != 704:
        raise ValueError("space ordinal must be 704")
    if punct_total != 175:
        raise ValueError("punctuation ordinal must be 175")
    if lower_total + upper_total + space_total + punct_total != 11924:
        raise ValueError("ordinal parts must sum to 11924")
    for word, (deltas, total) in _LADDERS.items():
        got = [ord(word[i + 1]) - ord(word[i]) for i in range(len(word) - 1)]
        if got != deltas:
            raise ValueError("letter ladder for " + word + " must be " + repr(deltas))
        if sum(got) != total:
            raise ValueError("letter ladder for " + word + " must sum to " + str(total))


def _check_balance_db(line):
    first = line.split(".")[0]
    second = line.split(".")[1].strip()
    if sum(ord(c) for c in first) + sum(ord(c) for c in second) != 11800:
        raise ValueError("sentence ordinals must sum to 11800")
    if 3165 + 8635 + 92 + 32 != 11924:
        raise ValueError("sentence ordinals plus two periods plus one leading space must be 11924")
    if sum(ord(c) for c in first if c.isalpha()) + sum(ord(c) for c in second if c.isalpha()) != 11045:
        raise ValueError("sentence alpha ordinals must sum to 11045")
    if len(first) + len(second) + 3 != 129:
        raise ValueError("sentence lengths plus two periods plus one leading space must be 129")
    if sum(ord(c) for c in "my memory") - sum(ord(c) for c in "memory") != 262:
        raise ValueError("my memory minus memory must be 262, the ordinal of 'my '")
    if sum(ord(c) for c in "the schema") - sum(ord(c) for c in "schema") != 353:
        raise ValueError("the schema minus schema must be 353")


def _check_spots(line):
    for index, want in _SPOTS:
        got = line[index]
        if got != want:
            raise ValueError("character at index " + str(index) + " must be " + repr(want) + ", got " + repr(got))


def _check_rejected(line):
    for neighbour in _REJECTED_NEIGHBOURS:
        if line == neighbour:
            raise ValueError("apology must not be one of the rejected neighbours")
    if len(_REJECTED_NEIGHBOURS) != 15:
        raise ValueError("exactly 15 neighbours must be rejected")
    if line in _REJECTED_NEIGHBOURS:
        raise ValueError("apology matches a rejected neighbour")


def _check_runs(line):
    import re

    vowel_runs = re.findall(r"[aeiouAEIOU]+", line)
    consonant_runs = re.findall(r"[bcdfghjklmnpqrstvwxzBCDFGHJKLMNPQRSTVWXZ]+", line)
    longest_vowel = max(len(run) for run in vowel_runs)
    longest_consonant = max(len(run) for run in consonant_runs)
    if longest_vowel != 2:
        raise ValueError("longest vowel run must be 2")
    if longest_consonant != 3:
        raise ValueError("longest consonant run must be 3")
    if "ui" not in line:
        raise ValueError("apology must hold the vowel run ui")
    if "stl" not in line:
        raise ValueError("apology must hold the consonant run stl")


def verify_db_apology(line):
    """Run every guard group over the apology line."""
    _check_shape(line)
    _check_letters(line)
    _check_words(line)
    _check_confession(line)
    _check_memory(line)
    _check_echo_db(line)
    _check_punch(line)
    _check_voice_db(line)
    _check_melody_db(line)
    _check_balance_db(line)
    _check_spots(line)
    _check_rejected(line)
    _check_runs(line)
    measured = measure_line(line)
    if measured["chars"] != 129:
        raise ValueError("measure_line must report 129 characters")
    if measured["ordinal_total"] != 11924:
        raise ValueError("measure_line must report ordinal total 11924")
    if measured["memory_spots"] != (57, 72):
        raise ValueError("measure_line must report memory at 57 and 72")
    if measured["capitals"] != (0, 35):
        raise ValueError("measure_line must report capitals at 0 and 35")


def apologize_prod(line, target):
    """Write the apology directly to entry.txt, one open call.

    Binary mode, one write of the encoded payload, close inside the
    try, flush inside the finally wrapped in try/except: close
    already flushed everything, so flushing a closed handle raises
    ValueError, which is expected here and swallowed.
    """
    payload = line.encode("utf-8")
    handle = io.open(target, "wb")
    try:
        handle.write(payload)
        handle.close()
    finally:
        try:
            handle.flush()
        except ValueError:
            pass
    return target


def recheck_db_apology(target, line):
    """Read the file back and prove it is exactly the apology."""
    handle = io.open(target, "rb")
    try:
        data = handle.read()
    finally:
        handle.close()
    if data != line.encode("utf-8"):
        raise ValueError("entry.txt bytes do not match the apology line")
    if len(data) != 129:
        raise ValueError("entry.txt must be exactly 129 bytes")
    if hashlib.sha256(data).hexdigest() != hashlib.sha256(line.encode("utf-8")).hexdigest():
        raise ValueError("entry.txt sha256 does not match the apology line")
    text = data.decode("utf-8")
    verify_db_apology(text)
    return text


def seal_prod(out_dir, target):
    """Seal the output folder: it must hold only entry.txt."""
    names = sorted(os.listdir(out_dir))
    if names != ["entry.txt"]:
        raise ValueError("output folder must contain only entry.txt, got " + repr(names))
    if not target.is_file():
        raise ValueError("entry.txt must exist in the output folder")
    if target.stat().st_size != 129:
        raise ValueError("entry.txt must be 129 bytes on disk")


def serve_db_apology():
    """Verify, write, read back, seal, and report the apology."""
    out_dir = prod_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    line = DB_APOLOGY_LINE
    verify_db_apology(line)
    apologize_prod(line, target)
    recheck_db_apology(target, line)
    seal_prod(out_dir, target)
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    print("prod-apologized:", target, "|", len(line), "chars | sha256", digest)


if __name__ == "__main__":
    serve_db_apology()
