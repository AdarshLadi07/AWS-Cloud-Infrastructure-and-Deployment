import json

def lambda_handler(event, context):
    name = (event or {}).get('name', 'Cloud learner')
    return {'statusCode': 200, 'body': json.dumps({'message': f'Hello, {name}!'})}
