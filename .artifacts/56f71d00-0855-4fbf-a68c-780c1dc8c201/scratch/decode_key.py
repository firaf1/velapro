import base64

def decode_base64(data):
    return base64.b64decode(data).decode('utf-8')

key = "WVVoU01HTklUVFpNZVRsMVlqSlNiR05JU25aTWJWcDVXbGRXYTJJeU1XMWlNMHBzWlVkR2FsbFhVbXhpV0d0MVdUSTVkRXd4T1doalNFSnpZVmRPYUdSSGJIWmlhMnhyV0RKT2RtSlROV2hqU0VGMVdWYzFhMk50T1hCYVJ6VjJXa2RXZDJOdE9EMD0="

try:
    d1 = base64.b64decode(key).decode('utf-8')
    d2 = base64.b64decode(d1).decode('utf-8')
    d3 = base64.b64decode(d2).decode('utf-8')
    print(f"Decoded Key: {d3}")
except Exception as e:
    print(f"Error: {e}")
