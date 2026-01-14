class SafetyScoreCalculator:
    def __init__(self):
        self.weights = {
            'speed': 0.20,
            'acceleration': 0.15,
            'braking': 0.20,
            'following_distance': 0.25,
            'lane_keeping': 0.10,
            'reaction_time': 0.10
        }
    
    def calculate_score(self, telemetry_df):
        # Combina múltiples factores
        # Retorna score 0-100
        pass
    
    def detect_risky_events(self, telemetry_df):
        # Identifica eventos: frenadas bruscas, 
        # aceleraciones agresivas, distancias cortas
        pass