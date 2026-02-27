class ReviewerAgent:

    def validate(self, file):

        try:
            with open(file) as f:
                compile(f.read(), file, "exec")

            return True

        except Exception as e:

            print("Validation error:", e)
            return False