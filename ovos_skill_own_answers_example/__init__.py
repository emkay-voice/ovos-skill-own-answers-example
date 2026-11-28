# Your own answers – made with Emkay Blocks (https://blocks.emkay.ai).
# The blocks are in blocks.json in the repository; open it in Emkay Blocks to change them.
from difflib import SequenceMatcher
from ovos_workshop.decorators import common_query
from ovos_workshop.skills import OVOSSkill


def _alike(a, b):
    """How alike two sentences are, 0..1."""
    words = lambda s: " ".join("".join(c if c.isalnum() else " " for c in (s or "").lower()).split())
    return SequenceMatcher(None, words(a), words(b)).ratio()


class YourOwnAnswersSkill(OVOSSkill):
    @common_query()
    def match_common_query(self, phrase, lang):
        """Someone asked something: (our answer, how sure 0..1), or None if it isn't ours."""
        best, score = None, 0.0
        for questions, answer, data in [
            ("asked_1.list", "answer_1", {}),
            ("asked_2.list", "answer_2", {}),
            ("asked_3.list", "answer_3", {}),
        ]:
            path = self.find_resource(questions, lang=lang)
            for question in open(path, encoding="utf-8") if path else []:
                alike = _alike(phrase, question)
                if alike > score:
                    best, score = (answer, data), alike
        if score < 0.75:
            return None
        return self.load_lang(lang=lang).render_dialog(*best), min(score, 0.95)
