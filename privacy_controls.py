import hashlib
import hmac
import math
from datetime import datetime, timezone

SECRET_SALT = b"pulseguard_hsm_vault_key_2026"

class PrivacyByDesignProcessor:
    def __init__(self):
        self.identity_vault = {}   # Таблиця PII (ізольована)
        self.health_data_lake = {} # Таблиця медичних даних (псевдонімізована)

    def pseudonymize_user(self, email: str) -> str:
        """GDPR Art. 25 & 32: Псевдонімізація ідентифікатора через HMAC-SHA256."""
        pseudo_id = hmac.new(SECRET_SALT, email.encode("utf-8"), hashlib.sha256).hexdigest()[:16]
        self.identity_vault[pseudo_id] = {"email": email, "created_at": datetime.now(timezone.utc).isoformat()}
        return pseudo_id

    @staticmethod
    def filter_gps_privacy_zone(route: list[tuple[float, float]], home_coords: tuple[float, float], radius_m: float = 300.0) -> list[tuple[float, float]]:
        """Data Minimization: Обрізання точок маршруту в радіусі 300м від дому користувача."""
        def haversine(c1, c2):
            R = 6371000
            phi1, phi2 = math.radians(c1[0]), math.radians(c2[0])
            dphi = math.radians(c2[0] - c1[0])
            dlambda = math.radians(c2[1] - c1[1])
            a = math.sin(dphi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2)**2
            return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1 - a))

        return [pt for pt in route if haversine(pt, home_coords) > radius_m]

    def ingest_telemetry(self, pseudo_id: str, heart_rate: int, sleep_hours: float, gps_route: list, consent: dict):
        """Privacy by Default: Обробка лише дозволених категорій даних."""
        if not consent.get("health_monitoring", False):
            raise PermissionError("GDPR Art. 9: Відсутня явна згода на обробку медичних даних.")

        record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "heart_rate_bpm": heart_rate,
            "sleep_hours": sleep_hours,
            "gps_route": gps_route if consent.get("gps_tracking", False) else None
        }
        self.health_data_lake.setdefault(pseudo_id, []).append(record)

    def right_to_erasure(self, email: str):
        """GDPR Art. 17: Повне видалення даних користувача (Crypto-shredding / Purge)."""
        pseudo_id = hmac.new(SECRET_SALT, email.encode("utf-8"), hashlib.sha256).hexdigest()[:16]
        self.identity_vault.pop(pseudo_id, None)
        self.health_data_lake.pop(pseudo_id, None)
        print(f"[GDPR Art. 17] Усі дані для {pseudo_id} безповоротно видалено.")

if __name__ == "__main__":
    pbd = PrivacyByDesignProcessor()
    uid = pbd.pseudonymize_user("student@example.com")
    home = (50.4501, 30.5234)
    raw_route = [(50.4502, 30.5235), (50.4550, 30.5300), (50.4600, 30.5350)]
    safe_route = pbd.filter_gps_privacy_zone(raw_route, home)

    pbd.ingest_telemetry(
        pseudo_id=uid,
        heart_rate=72,
        sleep_hours=7.5,
        gps_route=safe_route,
        consent={"health_monitoring": True, "gps_tracking": True}
    )
    print("Збережений псевдонімізований запис:", pbd.health_data_lake[uid])
    pbd.right_to_erasure("student@example.com")
