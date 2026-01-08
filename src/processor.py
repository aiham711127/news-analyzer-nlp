class TextProcessor:
    def __init__(self, nlp_model):
        self.nlp = nlp_model

    def get_pos_tags(self, text, tag_type):
        """استخراج كلمات اعتمادًا على POS"""
        doc = self.nlp(text)
        return [token.text for token in doc if token.pos_ == tag_type]

    def get_entities(self, text, entity_type):
        """استخراج كيان مثل ORG, PERSON, MONEY"""
        doc = self.nlp(text)
        return [ent.text for ent in doc.ents if ent.label_ == entity_type]

    def get_lemmas(self, text):
        """إرجاع الكلمات بصيغة Lemma"""
        doc = self.nlp(text)
        return [token.lemma_ for token in doc]

    def get_sentences(self, text):
        """تجزئة النص إلى جمل"""
        doc = self.nlp(text)
        return [sent.text.strip() for sent in doc.sents]
