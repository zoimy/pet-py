from fastapi import APIRouter
from pydantic import BaseModel, Field
from fastapi import FastAPI, Header,Depends, HTTPException, status
from app.auth import get_current_user
from app.database import insertSubcription, getSubscriptions, deleteSubcription, update_subscription


class SubscriptionCreate(BaseModel):
    name: str
    price: int = Field(gt=0)

router = APIRouter()

@router.post("/subscriptions")
def create_subscription(
    sub: SubscriptionCreate,
    email: str = Depends(get_current_user)
):
    insertSubcription(sub.name, email, sub.price)

    return {"message": "Subscription created"}


@router.get("/subscriptions")
def get_subscriptions(email: str = Depends(get_current_user)):
    rows = getSubscriptions(email)

    data = [{"name": r.name, "price": r.price} for r in rows]
    total_sum = sum(item["price"] for item in data)

    return {
        "subscriptions": data,
        "total_monthly_cost": total_sum
    }

@router.delete("/subscriptions/{name}")
def delete_subscription(name: str, email: str = Depends(get_current_user)):
    result = deleteSubcription(name, email)
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Subscription not found")

    return {"message": "Subscription deleted"}


@router.put("/subscriptions/{name}")
def update_sub(
        name: str,
        sub_update: SubscriptionCreate,
        email: str = Depends(get_current_user)
):
    result = update_subscription(name, sub_update.name, sub_update.price, email)

    if result.rowcount == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subscription not found"
        )

    return {"message": "Subscription updated successfully"}