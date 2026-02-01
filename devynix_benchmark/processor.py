from models import PropertyRaw, PropertyProcessed

def process_record(data: dict) -> dict | None:
    """
    Validates and processes raw property data.
    Calculates price_per_m2.
    Returns processed dictionary or None if invalid.
    """
    try:
        # 1. Validation using Pydantic
        raw_obj = PropertyRaw(**data)

        # 2. Logic: Validate price > 0
        if raw_obj.price <= 0:
            return None

        # 3. Logic: Calculate price_per_m2
        # Avoid division by zero
        if raw_obj.surface_total <= 0:
            price_per_m2 = 0.0
        else:
            price_per_m2 = raw_obj.price / raw_obj.surface_total

        # 4. Create processed object
        processed_obj = PropertyProcessed(
            **raw_obj.model_dump(),
            price_per_m2=price_per_m2
        )

        return processed_obj.model_dump()

    except Exception:
        # In a real app, we might log this error
        return None
