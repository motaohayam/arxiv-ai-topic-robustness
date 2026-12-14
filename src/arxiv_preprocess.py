"""Text preprocessing for the arXiv AI topic-modelling project."""
import re
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet as wn

# Words that appear in almost every abstract and say nothing about the topic
BOILERPLATE = {
    "paper", "papers", "propose", "proposed", "proposes", "present", "presents",
    "presented", "show", "shows", "shown", "result", "results", "method",
    "methods", "approach", "approaches", "using", "use", "used", "uses",
    "based", "novel", "new", "work", "works", "study", "existing", "recent",
    "recently", "state", "art", "demonstrate", "demonstrates", "demonstrated",
    "experiment", "experiments", "experimental", "extensive", "achieve",
    "achieves", "achieved", "outperform", "outperforms", "effectiveness",
    "introduce", "introduces", "introduced", "address", "provide",
    "provides", "different", "various", "can", "also", "may", "however",
    "thus", "within", "via", "well", "large", "number", "order",
    "two", "one", "first", "second", "e.g", "i.e", "et", "al",
    "improve", "require", "allow", "enable", "perform", "compared",
    "play", "crucial",
}
STOP = set(ENGLISH_STOP_WORDS) | BOILERPLATE
KEEP_SHORT = {"ai", "rl"}
PHRASE_STOP = {"code_available", "publicly_available", "wide_range", "high_quality",
               "real_world", "play_critical_role", "play_crucial_role", "time_consuming",
               "superior_performance", "publicly_available_dataset",
               "significant_improvement"}
# Words that must keep their form (field names, and words WordNet would cut wrongly)
KEEP_AS_IS = {"dynamics", "statistics", "physics", "mathematics", "economics",
              "graphics", "robotics", "analytics", "kinematics", "media",
              # added in Step 6d
              "species", "series"}
# Explicit fixes for words WordNet lemmatizes wrongly
OVERRIDES = {"serves": "serve", "proves": "prove", "delves": "delve",
             "interleaves": "interleave", "synapses": "synapse",
             "ellipses": "ellipse", "leaves": "leaf", "lives": "life",
             # added in Step 6d
             "axes": "axis", "focusses": "focus"}
BIG = 10 ** 9

PREFIXES = ["multi", "self", "semi", "non", "pre", "cross", "meta", "sub", "inter", "intra", "anti"]
PREFIX_RE = re.compile(r'\b(' + '|'.join(PREFIXES) + r')-(?=[a-z])')
# Bracketed acronyms such as (RL), (LLMs), (GNN): removed BEFORE lowercasing
ACRONYM_RE = re.compile(r'\(\s*[A-Z][A-Za-z0-9]*[A-Z][A-Za-z0-9]*s?\s*\)')


def tokenize(text):
    t = str(text)
    t = ACRONYM_RE.sub(' ', t)
    t = t.lower()
    t = re.sub(r'\$[^$]*\$', ' ', t)                # LaTeX math
    t = re.sub(r'\\[a-z]+', ' ', t)                 # LaTeX commands
    t = re.sub(r'https?://\S+|www\.\S+', ' ', t)    # URLs
    t = t.replace('end-to-end', 'endtoend')
    t = PREFIX_RE.sub(r'\1', t)                     # multi-modal -> multimodal
    t = t.replace('-', ' ')
    toks = re.findall(r'[a-z]+', t)
    return [w for w in toks if (len(w) >= 3 or w in KEEP_SHORT) and w not in STOP]


def build_lemma_map(unigram):
    """unigram: dict word -> count. Returns dict word -> base form."""
    lem = WordNetLemmatizer()
    m = {}
    for w in unigram:
        if w in KEEP_AS_IS:
            m[w] = w
            continue
        if w in OVERRIDES:
            m[w] = OVERRIDES[w]
            continue
        # "-sses" plurals/verbs (passes, discusses, losses, classes): drop the final "es"
        if w.endswith('sses') and len(w) >= 6:
            m[w] = w[:-2]
            continue
        # Step 6d: words ending in ss / us / is are not plurals (discuss, pass, bias, focus,
        # analysis). NLTK would pick the SHORTEST candidate (discuss -> discus), so keep them.
        if w.endswith(('ss', 'us', 'is')):
            m[w] = w
            continue
        l = lem.lemmatize(w, pos='n')
        if len(w) >= 4 and w.endswith('s'):
            v = lem.lemmatize(w, pos='v')
            # a base form that is a stopword never appears in the counts, so treat it as very frequent
            v_count = BIG if v in STOP else unigram.get(v, 0)
            if l != w:
                # noun reading found: prefer the verb reading only if it is clearly more
                # frequent (serves -> serve, not serf)
                if v not in (w, l) and unigram.get(l, 0) * 5 < v_count:
                    l = v
            else:
                if not wn.synsets(w) and unigram.get(w[:-1], 0) >= 3:
                    l = w[:-1]                       # unknown plural: llms -> llm
                elif v != w and v_count >= 3:
                    l = v                            # verb form: improves -> improve
        # Step 6d: a very short base form that never occurs as its own word is almost
        # always a plural acronym or an ambiguous word (nas -> na): keep the original
        if l != w and len(l) <= 3 and unigram.get(l, 0) == 0:
            l = w
        m[w] = l
    return m


def apply_lemmas(docs, lemma_map):
    out = []
    for d in docs:
        out.append([l for l in (lemma_map.get(w, w) for w in d) if l not in STOP])
    return out
