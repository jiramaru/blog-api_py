from fastapi import APIRouter, Depends, Query
from typing import List
from models.category import Category
from schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse
from models.user import User
from utils.response import SuccessResponse
from utils.exceptions import NotFoundException, ConflictException, ForbiddenException
from middlewares.auth import get_current_id


router = APIRouter("/api/v1/categories", tags=["categories"])


@router.get("/", response_model=List[CategoryResponse])
async def get_categories(
    skip: int = Query(0, ge=0), limit: int = Query(10, ge=1, le=100)
):
    """Get all categories with pagination"""
    categories = await Category.find().skip(skip).limit(limit).to_list()
    return categories


@router.get("/{category_id}", response_model=CategoryResponse)
async def get_category(category_id: str):
    """Get a single category"""
    category = await Category.get(category_id)
    if not category:
        raise NotFoundException("Category not found")
    return category


@router.post("/", response_model=CategoryResponse)
async def create_category(data: CategoryCreate, user_id: Depends(get_current_id)):
    """Create new category (admin only)"""
    user = await User.get(user_id)
    if user.role != "admin":
        raise ForbiddenException("Only admins create categories")

    # Check if category already exists
    existing = await Category.find_one({"name": data.name})
    if existing:
        raise ConflictException(f"Category '{data.name}' already exists")

    slug = data.name.lower().replace(" ", "-")
    category = Category(name=data.name, description=data.description, slug=slug)

    await Category.save(category)
    return category


@router.put("/{category_id}", response_model=CategoryResponse)
async def update_category(
    category_id: str, data: CategoryUpdate, user_id: str = Depends(get_current_id)
):
    """Update category (admin only)"""
    user = await User.get(user_id)
    if user.role != "admin":
        raise ForbiddenException("Only admins can update categories")

    category = await Category.get(category_id)
    if not category:
        raise NotFoundException("Category not found")

    # Update fields
    update_data = data.dict(exclude_unset=True)
    if "name" in update_data:
        update_data["slug"] = update_data["name"].lower().replace(" ", "-")

    await category.update({"$set": update_data})
    return category


@router.delete("/{category_id}", response_model=CategoryResponse)
async def delete_category(category_id: str, user_id: str = Depends(get_current_id)):
    """Delete category (admin only)"""
    user = await User.get(user_id)
    if user.role != "admin":
        raise ForbiddenException("Only admins can delete categories")

    category = await Category.find(category_id)
    if not category:
        raise NotFoundException("Category not found")

    await category.delete()
    return SuccessResponse("Category deleted successfully").dict()
