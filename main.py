from flask import Flask, request, jsonify
import requests
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder

app = Flask(__name__)

# AES encryption keys
key = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
iv = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])

# Protocol Buffers setup
_sym_db = _symbol_database.Default()
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\ndata.proto\"\xbb\x01\n\x04\x44\x61ta\x12\x0f\n\x07\x66ield_2\x18\x02 \x01(\x05\x12\x1e\n\x07\x66ield_5\x18\x05 \x01(\x0b\x32\r.EmptyMessage\x12\x1e\n\x07\x66ield_6\x18\x06 \x01(\x0b\x32\r.EmptyMessage\x12\x0f\n\x07\x66ield_8\x18\x08 \x01(\t\x12\x0f\n\x07\x66ield_9\x18\t \x01(\x05\x12\x1f\n\x08\x66ield_11\x18\x0b \x01(\x0b\x32\r.EmptyMessage\x12\x1f\n\x08\x66ield_12\x18\x0c \x01(\x0b\x32\r.EmptyMessage\"\x0e\n\x0c\x45mptyMessageb\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'data1_pb2', _globals)
Data = _sym_db.GetSymbol('Data')
EmptyMessage = _sym_db.GetSymbol('EmptyMessage')

# Dynamic URL selector
def get_url(region):
    region = region.lower()
    if region == "ind":
        return "https://client.ind.freefiremobile.com"
    elif region in {"br", "us", "sac", "na"}:
        return "https://client.us.freefiremobile.com"
    else:
        return "https://clientbp.ggblueshark.com"

@app.route('/update_bio', methods=['GET'])
def update_bio():
    access_token = request.args.get('access_token')
    bio = request.args.get('bio')

    if not access_token or not bio:
        return jsonify({"error": "Missing access_token or bio"}), 400

    # Step 1: Get JWT from external API
    jwt_api_url = f"https://jwt.falconx64.com/access_token={access_token}&key=zbi"
    jwt_response = requests.get(jwt_api_url)

    if jwt_response.status_code != 200:
        return jsonify({"error": "Failed to retrieve JWT"}), 500

    jwt_data = jwt_response.json()
    jwt_token = jwt_data.get("jwt")
    region = jwt_data.get("region", "ind").lower()

    if not jwt_token:
        return jsonify({"error": "JWT not found in response"}), 500

    # Step 2: Build protobuf data
    data = Data()
    data.field_2 = 17
    data.field_5.CopyFrom(EmptyMessage())
    data.field_6.CopyFrom(EmptyMessage())
    data.field_8 = bio
    data.field_9 = 1
    data.field_11.CopyFrom(EmptyMessage())
    data.field_12.CopyFrom(EmptyMessage())

    data_bytes = data.SerializeToString()
    padded_data = pad(data_bytes, AES.block_size)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    encrypted_data = cipher.encrypt(padded_data)

    # Step 3: Use dynamic URL based on region
    base_url = get_url(region)
    url_bio = f"{base_url}/UpdateSocialBasicInfo"

    headers = {
        "Expect": "100-continue",
        "Authorization": f"Bearer {jwt_token}",
        "X-Unity-Version": "2018.4.11f1",
        "X-GA": "v1 1",
        "ReleaseVersion": "OB49",
        "Content-Type": "application/x-www-form-urlencoded",
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 11; SM-A305F Build/RP1A.200720.012)",
        "Connection": "Keep-Alive",
        "Accept-Encoding": "gzip"
    }

    res_bio = requests.post(url_bio, headers=headers, data=encrypted_data)

    if res_bio.status_code == 200:
        return jsonify({
        "status": "success",
        "region": region,
        "bio": bio,
        "uid": jwt_data.get("uid"),
        "nickname": jwt_data.get("nickname"),
        "region": jwt_data.get("region"),
        "platform": jwt_data.get("platform"),
        "response": res_bio.text
    })
    else:
        return jsonify({
        "status": "error",
        "region": region,
        "bio": bio,
        "uid": jwt_data.get("uid"),
        "nickname": jwt_data.get("nickname"),
        "platform": jwt_data.get("platform"),
        "code": res_bio.status_code,
        "response": res_bio.text
        })

if __name__ == '__main__':
    app.run(debug=True)
