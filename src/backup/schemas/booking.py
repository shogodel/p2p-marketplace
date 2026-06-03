from marshmallow import Schema, fields

class BookingSchema(Schema):
    id = fields.Int(dump_only=True)
    service_id = fields.Int(required=True)
    start_time = fields.DateTime(required=True)
    status = fields.Str(dump_only=True)
    amount = fields.Float(dump_only=True)