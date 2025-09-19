import json
import pytest
from moto import mock_dynamodb
import boto3
from decimal import Decimal


@mock_dynamodb
def test_visitor_counter_increment():
    # Create mock DynamoDB table
    dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
    
    table = dynamodb.create_table(
        TableName='CR-vistor-count',
        KeySchema=[
            {'AttributeName': 'id', 'KeyType': 'HASH'}
        ],
        AttributeDefinitions=[
            {'AttributeName': 'id', 'AttributeType': 'S'}
        ],
        BillingMode='PAY_PER_REQUEST'
    )
    
    # Put initial item
    table.put_item(Item={'id': 'counter', 'count': 5})
    
    # Test the increment logic
    response = table.get_item(Key={'id': 'counter'})
    current_count = int(response['Item']['count'])
    new_count = current_count + 1
    
    table.put_item(Item={'id': 'counter', 'count': new_count})
    
    # Verify the count increased
    response = table.get_item(Key={'id': 'counter'})
    assert int(response['Item']['count']) == 6

@mock_dynamodb 
def test_visitor_counter_new_record():
    # Test when no existing record
    dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
    
    table = dynamodb.create_table(
        TableName='CR-vistor-count',
        KeySchema=[
            {'AttributeName': 'id', 'KeyType': 'HASH'}
        ],
        AttributeDefinitions=[
            {'AttributeName': 'id', 'AttributeType': 'S'}
        ],
        BillingMode='PAY_PER_REQUEST'
    )
    
    # Test with no existing record
    response = table.get_item(Key={'id': 'counter'})
    
    if 'Item' in response:
        current_count = int(response['Item']['count'])
    else:
        current_count = 0
    
    new_count = current_count + 1
    table.put_item(Item={'id': 'counter', 'count': new_count})
    
    # Should be 1 for new record
    response = table.get_item(Key={'id': 'counter'})
    assert int(response['Item']['count']) == 1

if __name__ == "__main__":
    test_visitor_counter_increment()
    test_visitor_counter_new_record()
    print("All tests passed!")