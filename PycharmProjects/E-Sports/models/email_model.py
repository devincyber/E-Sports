class EmailModel:
    def __init__(self, subject: str, body: str):
        self.subject = subject
        self.body = body


class TournamentEmail(EmailModel):
    def __init__(self, subject: str, body: str, to_address: str):
        super().__init__(subject, body)
        self.to = to_address