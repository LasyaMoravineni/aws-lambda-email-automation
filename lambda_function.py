import json
import boto3
import os

def lambda_handler(event, context):
    sns = boto3.client('sns')
    s3 = boto3.client('s3')

    topic_arn = os.environ['SNS_TOPIC_ARN']
    config_bucket = os.environ['CONFIG_BUCKET']  # your S3 bucket name
    config_file = os.environ.get('CONFIG_FILE', 'sre-access-democonnect-dummy.json')  # default file name

    # Step 1: Read user input from event 
    action = event.get('action')  # Onboarding or Offboarding
    product = event.get('product')  # DemoConnect, DemoCampaign, DemoGateway, or All
    email = event.get('email')  # resource email

    # Step 2: Load product access details from S3
    try:
        response = s3.get_object(Bucket=config_bucket, Key=config_file)
        product_data = json.loads(response['Body'].read().decode('utf-8'))
    except Exception as e:
        return {"statusCode": 500, "body": f"Error reading JSON from S3: {str(e)}"}

    # Step 3: Validate product
    if product not in product_data:
        return {"statusCode": 400, "body": f"Invalid product: {product}"}


    # Step 4: Build email message
    subject = f"[{action}] Access Request for {product}"
    message = (
        f"Hello Team,\n\n"
        f"Please process the {action.lower()} request for {email} "
        f"on product {product}.\n\n"
        f"Thanks,\nSRE Automation"
    )

    # Step 5: Publish to SNS
    try:
        sns.publish(
            TopicArn=topic_arn,
            Subject=subject,
            Message=message
        )
        return {"statusCode": 200, "body": f"Email sent successfully for {product} to {email}"}
    except Exception as e:
        return {"statusCode": 500, "body": f"Error sending SNS message: {str(e)}"}