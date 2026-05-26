from .models import SiteSettings

def hex_to_rgb(hex_str):
    if not hex_str:
        return "13, 110, 253"
    hex_str = hex_str.lstrip('#')
    try:
        if len(hex_str) == 6:
            r = int(hex_str[0:2], 16)
            g = int(hex_str[2:4], 16)
            b = int(hex_str[4:6], 16)
            return f"{r}, {g}, {b}"
    except ValueError:
        pass
    return "13, 110, 253"

def site_settings(request):
    settings = SiteSettings.get_settings()
    primary_rgb = hex_to_rgb(settings.primary_color)
    secondary_rgb = hex_to_rgb(settings.secondary_color)
    
    return {
        'settings': settings,
        'primary_rgb': primary_rgb,
        'secondary_rgb': secondary_rgb,
    }
