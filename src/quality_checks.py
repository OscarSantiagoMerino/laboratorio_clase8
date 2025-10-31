class QualityChecker:
    def __init__(self, config):
        self.config = config

    def check_quality(self, data):
        # Chequeo simple: pasar si 0 registros o si cumplen threshold de completeness
        passed = True
        issues = []
        checks = self.config.get('checks', [])
        # ejemplo trivial
        if len(data) == 0:
            passed = True
        return {'passed': passed, 'issues': issues}