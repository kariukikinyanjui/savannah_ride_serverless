import os
from pynamodb.models import Model
from pynamodb.attributes import UnicodeAttribute, UTCDateTimeAttribute


class UserProfile(Model):
    class Meta:
        # 1. The Table Name is DynamoDB
        table_name = 'SavannahUserProfiles'

        # 2. Region is required for PynamoDB to know where to talk
        region = 'us-east-1'

        # 3. THE CRITICAL PART FOR LOCALSTACK
        # This checks if we are running locally. If 'DYNAMODB_HOST' isn't set,
        # it defaults to localhost:4566 (LocalStack's port).
        # When we deploy to real AWS, Zappa won't set this var, so it uses real AWS.
        host = os.environ.get('DYNAMODB_HOST', 'http://localhost:4566')

    # Partition Key: Email (Unique Identifier)
    # In DynamoDB, we don't usually use auto-incrementing IDs (1,2,3).
    # We use natural keys like email.
    email = UnicodeAttribute(hash_key=True)

    # Attributes (No Max Length enforcement like SQL, but types matter)
    full_name = UnicodeAttribute()
    phone_number = UnicodeAttribute()
    created_at = UTCDateTimeAttribute()
