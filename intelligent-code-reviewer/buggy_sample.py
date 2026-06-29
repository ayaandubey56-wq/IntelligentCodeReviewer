from cv2 import transform


def process_data(data):
    # Fixed function name and import; apply transform to active items
    result = []
    for item in data:
        if getattr(item, 'active', False):
            result.append(transform(item))
    return result