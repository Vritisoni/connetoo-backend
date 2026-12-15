from django.db import migrations


FORWARD_SQL = """
-- Customer address location sync
CREATE OR REPLACE FUNCTION public.sync_customer_address_location()
RETURNS trigger AS $$
BEGIN
    IF NEW.latitude IS NULL OR NEW.longitude IS NULL
       OR NEW.latitude NOT BETWEEN -90 AND 90
       OR NEW.longitude NOT BETWEEN -180 AND 180 THEN
        NEW.location := NULL;
    ELSE
        NEW.location := ST_SetSRID(
            ST_MakePoint(
                NEW.longitude::double precision,
                NEW.latitude::double precision
            ),
            4326
        )::geography;
    END IF;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER customer_addresses_location_sync
BEFORE INSERT OR UPDATE OF latitude, longitude
ON public.customer_addresses
FOR EACH ROW
EXECUTE FUNCTION public.sync_customer_address_location();


-- Seller location sync
CREATE OR REPLACE FUNCTION public.sync_seller_location()
RETURNS trigger AS $$
BEGIN
    IF NEW.latitude IS NULL OR NEW.longitude IS NULL
       OR NEW.latitude NOT BETWEEN -90 AND 90
       OR NEW.longitude NOT BETWEEN -180 AND 180 THEN
        NEW.location := NULL;
    ELSE
        NEW.location := ST_SetSRID(
            ST_MakePoint(
                NEW.longitude::double precision,
                NEW.latitude::double precision
            ),
            4326
        )::geography;
    END IF;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER seller_profile_location_sync
BEFORE INSERT OR UPDATE OF latitude, longitude
ON public.accounts_sellerprofile
FOR EACH ROW
EXECUTE FUNCTION public.sync_seller_location();
"""


REVERSE_SQL = """
DROP TRIGGER IF EXISTS customer_addresses_location_sync
ON public.customer_addresses;

DROP TRIGGER IF EXISTS seller_profile_location_sync
ON public.accounts_sellerprofile;

DROP FUNCTION IF EXISTS public.sync_customer_address_location();

DROP FUNCTION IF EXISTS public.sync_seller_location();
"""


class Migration(migrations.Migration):

    dependencies = [
        ("locations", "0002_add_postgis_location"),
    ]

    operations = [
        migrations.RunSQL(
            sql=FORWARD_SQL,
            reverse_sql=REVERSE_SQL,
        ),
    ]