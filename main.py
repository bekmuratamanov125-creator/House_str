import uvicorn
from fastapi import FastAPI
from my_site.api import user, region, city, property, property_image, review, auth, district, predict
from my_site.admin.setup import setup_admin


house_app = FastAPI()

setup_admin(house_app)
house_app.include_router(auth.auth_router)
house_app.include_router(user.user_router)
house_app.include_router(region.region_router)
house_app.include_router(city.city_router)
house_app.include_router(property.property_router)
house_app.include_router(property_image.property_image_router)
house_app.include_router(review.review_router)
house_app.include_router(district.district_router)
house_app.include_router(predict.predict_router)

if __name__ == '__main__':
    uvicorn.run(house_app, host='127.0.0.1', port=8000)