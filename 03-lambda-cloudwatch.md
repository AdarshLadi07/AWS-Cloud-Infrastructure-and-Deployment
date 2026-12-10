# Lambda and CloudWatch
1. Create a Python Lambda function using an available supported runtime and a basic execution role for logging. Do not expose a public function URL.
2. Paste lambda/lambda_function.py into the console and deploy. Handler: lambda_function.lambda_handler.
3. Test with {"name":"AWS learner"}. Expected statusCode: 200, with a greeting in the body.
4. Inspect the execution logs in CloudWatch and record the observed result.
5. Delete the function and its log group after testing; remove the dedicated execution role if unused and authorized.
