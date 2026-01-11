from fastapi import APIRouter

router = APIRouter(prefix="/proxy", tags=["proxy"])


@router.get("/")
async def proxy_info():
    return {
        "message": "api proxy endpoints",
        "status": "ready for implementation"
    }