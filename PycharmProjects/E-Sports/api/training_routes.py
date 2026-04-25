from fastapi import APIRouter

router = APIRouter(prefix="/v1/training", tags=["Cybersecurity Training"])


@router.get("/tips")
def get_safety_tips():
    return {
        "module": "Wales E-Sports Cybersecurity Training",
        "tips": [
            "Never share your password with teammates.",
            "Use a different password for each account.",
            "Enable MFA on all gaming accounts.",
            "Never click suspicious links in chats.",
            "Report suspicious players immediately.",
        ],
    }


@router.get("/complete")
def complete_training():
    return {
        "success": True,
        "message": "Training completed.",
        "reward": "100 EsportCoins",
        "coins_awarded": 100,
    }