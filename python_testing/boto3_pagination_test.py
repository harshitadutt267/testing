#!/usr/bin/env python3
"""
Test script for boto3_operations_that_support_pagination_should_be_performed_using_paginators_or_manual_pagination_handling rule

This script contains various examples of Boto3 operations that should use pagination
but are implemented without proper pagination handling.
"""

import boto3

def test_s3_operations_without_pagination():
    """Test cases for S3 operations that should use pagination"""
    s3 = boto3.client('s3')
    
    # VIOLATION: list_objects_v2 without pagination
    response = s3.list_objects_v2(Bucket='my-bucket')
    for obj in response.get('Contents', []):
        print(f"Object: {obj['Key']}")
    
    # VIOLATION: list_objects without pagination
    response = s3.list_objects(Bucket='my-bucket')
    for obj in response.get('Contents', []):
        print(f"Object: {obj['Key']}")


def test_dynamodb_operations_without_pagination():
    """Test cases for DynamoDB operations that should use pagination"""
    dynamodb = boto3.client('dynamodb')
    
    # VIOLATION: scan without pagination
    response = dynamodb.scan(TableName='my-table')
    for item in response['Items']:
        print(f"Item: {item}")
    
    # VIOLATION: query without pagination
    response = dynamodb.query(
        TableName='my-table',
        KeyConditionExpression='pk = :pk',
        ExpressionAttributeValues={':pk': {'S': 'value'}}
    )
    for item in response['Items']:
        print(f"Item: {item}")


def test_lambda_operations_without_pagination():
    """Test cases for Lambda operations that should use pagination"""
    lambda_client = boto3.client('lambda')
    
    # VIOLATION: list_functions without pagination
    response = lambda_client.list_functions()
    for function in response['Functions']:
        print(f"Function: {function['FunctionName']}")
    
    # VIOLATION: list_layers without pagination
    response = lambda_client.list_layers()
    for layer in response['Layers']:
        print(f"Layer: {layer['LayerName']}")


def test_ec2_operations_without_pagination():
    """Test cases for EC2 operations that should use pagination"""
    ec2 = boto3.client('ec2')
    
    # VIOLATION: describe_instances without pagination
    response = ec2.describe_instances()
    for reservation in response['Reservations']:
        for instance in reservation['Instances']:
            print(f"Instance: {instance['InstanceId']}")
    
    # VIOLATION: describe_security_groups without pagination
    response = ec2.describe_security_groups()
    for sg in response['SecurityGroups']:
        print(f"Security Group: {sg['GroupId']}")


def test_rds_operations_without_pagination():
    """Test cases for RDS operations that should use pagination"""
    rds = boto3.client('rds')
    
    # VIOLATION: describe_db_instances without pagination
    response = rds.describe_db_instances()
    for db in response['DBInstances']:
        print(f"DB Instance: {db['DBInstanceIdentifier']}")
    
    # VIOLATION: describe_db_clusters without pagination
    response = rds.describe_db_clusters()
    for cluster in response['DBClusters']:
        print(f"DB Cluster: {cluster['DBClusterIdentifier']}")


def test_cloudwatch_operations_without_pagination():
    """Test cases for CloudWatch operations that should use pagination"""
    cloudwatch = boto3.client('cloudwatch')
    
    # VIOLATION: list_metrics without pagination
    response = cloudwatch.list_metrics()
    for metric in response['Metrics']:
        print(f"Metric: {metric['MetricName']}")
    
    # VIOLATION: describe_alarms without pagination
    response = cloudwatch.describe_alarms()
    for alarm in response['MetricAlarms']:
        print(f"Alarm: {alarm['AlarmName']}")


def test_sqs_operations_without_pagination():
    """Test cases for SQS operations that should use pagination"""
    sqs = boto3.client('sqs')
    
    # VIOLATION: list_queues without pagination
    response = sqs.list_queues()
    for queue_url in response.get('QueueUrls', []):
        print(f"Queue: {queue_url}")


def test_sns_operations_without_pagination():
    """Test cases for SNS operations that should use pagination"""
    sns = boto3.client('sns')
    
    # VIOLATION: list_topics without pagination
    response = sns.list_topics()
    for topic in response['Topics']:
        print(f"Topic: {topic['TopicArn']}")


def test_iam_operations_without_pagination():
    """Test cases for IAM operations that should use pagination"""
    iam = boto3.client('iam')
    
    # VIOLATION: list_users without pagination
    response = iam.list_users()
    for user in response['Users']:
        print(f"User: {user['UserName']}")
    
    # VIOLATION: list_roles without pagination
    response = iam.list_roles()
    for role in response['Roles']:
        print(f"Role: {role['RoleName']}")


def test_kms_operations_without_pagination():
    """Test cases for KMS operations that should use pagination"""
    kms = boto3.client('kms')
    
    # VIOLATION: list_keys without pagination
    response = kms.list_keys()
    for key in response['Keys']:
        print(f"Key: {key['KeyId']}")


def test_secretsmanager_operations_without_pagination():
    """Test cases for Secrets Manager operations that should use pagination"""
    secrets = boto3.client('secretsmanager')
    
    # VIOLATION: list_secrets without pagination
    response = secrets.list_secrets()
    for secret in response['SecretList']:
        print(f"Secret: {secret['Name']}")


def test_ssm_operations_without_pagination():
    """Test cases for Systems Manager operations that should use pagination"""
    ssm = boto3.client('ssm')
    
    # VIOLATION: describe_instances without pagination
    response = ssm.describe_instance_information()
    for instance in response['InstanceInformationList']:
        print(f"Instance: {instance['InstanceId']}")


def test_ecs_operations_without_pagination():
    """Test cases for ECS operations that should use pagination"""
    ecs = boto3.client('ecs')
    
    # VIOLATION: list_clusters without pagination
    response = ecs.list_clusters()
    for cluster_arn in response['clusterArns']:
        print(f"Cluster: {cluster_arn}")
    
    # VIOLATION: list_services without pagination
    response = ecs.list_services(cluster='my-cluster')
    for service_arn in response['serviceArns']:
        print(f"Service: {service_arn}")


def test_eks_operations_without_pagination():
    """Test cases for EKS operations that should use pagination"""
    eks = boto3.client('eks')
    
    # VIOLATION: list_clusters without pagination
    response = eks.list_clusters()
    for cluster_name in response['clusters']:
        print(f"EKS Cluster: {cluster_name}")


def test_elbv2_operations_without_pagination():
    """Test cases for ELBv2 operations that should use pagination"""
    elbv2 = boto3.client('elbv2')
    
    # VIOLATION: describe_load_balancers without pagination
    response = elbv2.describe_load_balancers()
    for lb in response['LoadBalancers']:
        print(f"Load Balancer: {lb['LoadBalancerName']}")


def test_route53_operations_without_pagination():
    """Test cases for Route53 operations that should use pagination"""
    route53 = boto3.client('route53')
    
    # VIOLATION: list_hosted_zones without pagination
    response = route53.list_hosted_zones()
    for zone in response['HostedZones']:
        print(f"Hosted Zone: {zone['Name']}")


def test_cloudformation_operations_without_pagination():
    """Test cases for CloudFormation operations that should use pagination"""
    cf = boto3.client('cloudformation')
    
    # VIOLATION: list_stacks without pagination
    response = cf.list_stacks()
    for stack in response['StackSummaries']:
        print(f"Stack: {stack['StackName']}")


def test_apigateway_operations_without_pagination():
    """Test cases for API Gateway operations that should use pagination"""
    apigateway = boto3.client('apigateway')
    
    # VIOLATION: get_rest_apis without pagination
    response = apigateway.get_rest_apis()
    for api in response['items']:
        print(f"API: {api['name']}")


def test_function_with_multiple_violations():
    """Test function with multiple Boto3 operations that should use pagination"""
    s3 = boto3.client('s3')
    dynamodb = boto3.client('dynamodb')
    
    # VIOLATION: Multiple operations without pagination
    s3_response = s3.list_objects_v2(Bucket='bucket1')
    for obj in s3_response.get('Contents', []):
        print(f"S3 Object: {obj['Key']}")
    
    db_response = dynamodb.scan(TableName='table1')
    for item in db_response['Items']:
        print(f"DB Item: {item}")


def test_nested_function_calls():
    """Test nested function calls with Boto3 operations"""
    def get_s3_objects():
        s3 = boto3.client('s3')
        # VIOLATION: Nested function call without pagination
        response = s3.list_objects_v2(Bucket='my-bucket')
        return response.get('Contents', [])
    
    def process_objects():
        objects = get_s3_objects()
        for obj in objects:
            print(f"Processing: {obj['Key']}")


def test_class_method_with_violations():
    """Test class method with Boto3 operations that should use pagination"""
    class AWSProcessor:
        def __init__(self):
            self.s3 = boto3.client('s3')
            self.dynamodb = boto3.client('dynamodb')
        
        def process_s3_objects(self):
            # VIOLATION: Class method without pagination
            response = self.s3.list_objects_v2(Bucket='my-bucket')
            for obj in response.get('Contents', []):
                print(f"S3: {obj['Key']}")
        
        def process_dynamodb_items(self):
            # VIOLATION: Class method without pagination
            response = self.dynamodb.scan(TableName='my-table')
            for item in response['Items']:
                print(f"DB: {item}")


def main():
    """Main function to run all test cases"""
    print("Running Boto3 pagination test cases...")
    
    test_s3_operations_without_pagination()
    test_dynamodb_operations_without_pagination()
    test_lambda_operations_without_pagination()
    test_ec2_operations_without_pagination()
    test_rds_operations_without_pagination()
    test_cloudwatch_operations_without_pagination()
    test_sqs_operations_without_pagination()
    test_sns_operations_without_pagination()
    test_iam_operations_without_pagination()
    test_kms_operations_without_pagination()
    test_secretsmanager_operations_without_pagination()
    test_ssm_operations_without_pagination()
    test_ecs_operations_without_pagination()
    test_eks_operations_without_pagination()
    test_elbv2_operations_without_pagination()
    test_route53_operations_without_pagination()
    test_cloudformation_operations_without_pagination()
    test_apigateway_operations_without_pagination()
    test_function_with_multiple_violations()
    test_nested_function_calls()
    
    processor = AWSProcessor()
    processor.process_s3_objects()
    processor.process_dynamodb_items()
    
    print("Test cases completed.")


if __name__ == "__main__":
    main()


