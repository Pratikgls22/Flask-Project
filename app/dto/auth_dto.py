
def auth_schema():
    from app import ma

    class AuthRequestSchema(ma.Schema):
        email = ma.String(required=True)
        password = ma.String(required=True)

    class AuthResponseSchema(ma.Schema):
        access_token = ma.String(required=True)
        expires_in = ma.Integer(required=True)
        user = ma.Dict(required=True)

    auth_request_schema = AuthRequestSchema()
    auth_response_schema = AuthResponseSchema()

    return auth_response_schema, auth_request_schema,

auth_response_schema, auth_request_schema = auth_schema()
