from ninja import Router, Schema

from flowers_and_vase.models import Flower, Vase

router = Router(tags=["Flowers and Vase"])

class FlowerOut(Schema):
    id: int
    name: str
    color: str
    x_position: float
    y_position: float
    sprite_center_x: float
    sprite_center_y: float
    sprite: str  # URL to the sprite image
    particle_sprite: str  # URL to the particle sprite image
    width: float
    height: float
    z_index: int
    flip_horizontal: bool
    
class FlowerUpdate(Schema):
    x_position: float
    y_position: float
    z_index: int

class ErrorOut(Schema):
    detail: str

@router.get("/flowers", response={200: list[FlowerOut], 404: ErrorOut}, tags=["Flowers"])
def get_flowers(request):
    if not Flower.objects.exists():
        return 404, {"detail": "No flowers found."}
    return Flower.objects.all()

# update flower positions in the vase
@router.put("/flowers", response={201: FlowerOut, 400: ErrorOut}, tags=["Flowers"])
def update_flower_positions(request, flower_id: int, flower_update: FlowerUpdate):
    try:
        flower = Flower.objects.get(id=flower_id)
    except Flower.DoesNotExist:
        return 400, {"detail": "Flower not found."}

    flower.x_position = flower_update.x_position
    flower.y_position = flower_update.y_position
    flower.z_index = flower_update.z_index
    flower.save()

    return 201, flower

class VaseOut(Schema):
    name: str
    sprite_center_x: float
    sprite_center_y: float
    sprite: str  # URL to the sprite image
    width: float
    height: float

@router.get("/vase", response={200: VaseOut, 404: ErrorOut}, tags=["Vase"])
def get_vase(request):
    if not Vase.objects.exists():
        return 404, {"detail": "No vase found."}
    return Vase.objects.first()