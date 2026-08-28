import re


class AnswerGenerator:

    def generate(
        self,
        question,
        context
    ):

        if not question or not question.strip():

            raise ValueError(
                "Question cannot be empty."
            )

        if not context or not context.strip():

            return (
                "I could not find enough information "
                "in the available documents to answer "
                "this question."
            )

        sentences = self._extract_sentences(
            context
        )

        best_sentence = self._find_best_sentence(
            question,
            sentences
        )

        if best_sentence:

            return best_sentence

        return (
            "I could not find a clear answer "
            "in the available documents."
        )


    def _extract_sentences(
        self,
        context
    ):

        sentences = []

        for line in context.splitlines():

            line = line.strip()

            if not line:
                continue

            if line.startswith("SOURCE "):
                continue

            if line.startswith("---"):
                continue

            line_sentences = re.split(
                r"(?<=[.!?])\s+",
                line
            )

            for sentence in line_sentences:

                sentence = sentence.strip()

                if sentence:
                    sentences.append(sentence)

        return sentences


    def _find_best_sentence(
        self,
        question,
        sentences
    ):

        question_words = set(
            re.findall(
                r"\b\w+\b",
                question.lower()
            )
        )

        best_sentence = None

        best_score = 0


        for sentence in sentences:

            sentence_words = set(
                re.findall(
                    r"\b\w+\b",
                    sentence.lower()
                )
            )

            score = len(
                question_words.intersection(
                    sentence_words
                )
            )


            if score > best_score:

                best_score = score

                best_sentence = sentence


        return best_sentence