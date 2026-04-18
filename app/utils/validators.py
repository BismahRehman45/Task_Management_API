from marshmallow import ValidationError, fields, Schema

class CorrectDataType(Schema):
    username = fields.Str()
    email = fields.Email()
    password = fields.Str()
    title= fields.Str()
    description= fields.Str()
    status= fields.Boolean()
    priority= fields.Str()
    role= fields.Str()
    due_date=fields.DateTime()
    category_name = fields.Str()
    category_id=fields.Integer()
    new_username = fields.Str()
    new_email = fields.Email()
    new_password = fields.Str()



class NonEmptyString(Schema):
    username = fields.Str(required=True)
    email = fields.Email(required= True)
    password = fields.Str(required= True)
    title= fields.Str(required= True)
    description= fields.Str(required= True)
    status= fields.Boolean(required= True)
    priority= fields.Str(required= True)
    role= fields.Str(required= True)
    category_name = fields.Str(required= True)
    category_id=fields.Str()
   





nonemptystring= NonEmptyString()
correctdatatype=CorrectDataType()
