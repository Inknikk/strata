# SAA-C03 Real Exam Bank 2 (Q66-Q130)

**1. A company uses a popular content management system CMS for its corporate website. However, the required patching and maintenance are burdensome. The company is redesigning its website and wants a new solution. The website will be updated four times a year and does not need to have any dynamic content available. The solution must provide high scalability and enhanced security. Which combination of changes will meet these requirements with the least operational overhead?**
- A. Choose two. Configure Amazon CloudFront in front of the website to use HTTPS functionality. ✅
- B. Deploy an AWS WAF Webaccl in front of the website to provide HTTPS functionality.
- C. Create and deploy an AWS Lambda function to manage and serve the website content.
- D. Create the new website and an Amazon S3 bucket. Deploy the website on the S3 bucket with static website hosting enabled. ✅
- E. Create the new website. Deploy the website by using an autoscaling group of Amazon EC2 instances behind an application load balancer.

---

**2. A company wants to run applications in containers in the AWS cloud. These applications are stateless and can tolerate disruptions within the underlying infrastructure. The company needs a solution that minimizes cost and operational overhead. What should a solutions architect do to meet these requirements?**
- A. Use spot instances in an Amazon EC2 autoscaling group to run the application containers.
- B. Use spot instances in an Amazon Elastic Kubernetes service, Amazon EKS managed node group. ✅
- C. Use on demand instances in an Amazon EC2 autoscaling group to run the application containers.
- D. Use on demand instances in an Amazon elastic Kubernetes service Amazon EKS managed node group.

---

**3. A company is implementing a new business application. The application runs on two Amazon EC2 instances and uses an Amazon S3 bucket for document storage. A solutions architect needs to ensure that the EC2 instances can access the S3 bucket. What should the solutions architect do to meet this requirement?**
- A. Create an IM role that grants access to the S3 bucket. Attach the role to the EC2 instances. ✅
- B. Create an IM policy that grants access to the S3 bucket. attach the policy to the EC2 instances. This is an incorrect solution. An IM policy is a document that defines permissions. Cannot be directly attached to an EC2 instance. A policy must be attached to an IM user group or role.
- C. Create an IM group that grants access to the S3 bucket. Attach the group to the EC2 instances. This is an incorrect solution. An IM group is a collection of IM users. You cannot attach an IM group to an EC2 instance.
- D. Create an IM user solution. While an IM user can have permissions to access S3, the user account has long-term credentials like a password or access keys. Storing these long-term credentials on an EC2 instance is a major security risk and is against AWS best practices. Therefore, the correct solution is a create an IM role

---

**4. A company's production environment consists of Amazon EC2 on demand instances that run constantly between Monday and Saturday. The instances must run for only 12 hours on Sunday and cannot tolerate interruptions. The company wants to cost optimize the production environment. requirements most cost effectively?**
- A. Purchase scheduled reserved instances for the EC2 instances that run for only 12 hours on Sunday. Purchase standard reserved instances for the EC2 instances that run constantly between Monday and Saturday. ✅
- B. Purchase convertible that run for only 12 hours on Sunday. Purchase standard reserved instances for the EC2 instances that run constantly between Monday and Saturday.
- C. Use spot instances for the EC2 instances that run for only 12 hours on Sunday. Purchase standard reserved instances for the EC2 instances that run constantly between Monday and Saturday.
- D. Use spot convertible reserved instances for the EC2 instances that run constantly between Monday and Saturday.

---

**5. A company needs to save the results from a medical trial to an Amazon S3 repository. The repository must allow a few scientists to add new files and must restrict all other users to readonly access. No users can have the ability to modify or delete any files in the repository. The company must keep every file in the repository for a minimum of one year after its creation date. Which solution will meet these requirements?**
- A. Use S3 object lock in governance mode with a legal hold of 1 year.
- B. Use S3 object lock in compliance mode with a retention period of 365 days. ✅
- C. Use an IM RO to restrict all users from deleting or changing objects in the S3 bucket. Use an S3 bucket policy to only allow the IM RO.
- D. Configure the S3 bucket to invoke an AWS Lambda function every time an object is added. Configure the function to track the hash of the saved object so that modified objects can be marked accordingly.

---

**6. A company hosts a website analytics application on a single Amazon EC2 on demand instance. The analytics application is highly resilient and is designed to run in stateless mode. The company notices that the application is showing signs of performance degradation during busy times and is presenting 5xx errors. The company needs to make the application scale seamlessly. Which solution will meet these requirements most cost effectively?**
- A. Create an Amazon machine image AMI of the web application. Use the AMI to launch a second EC2 on demand instance. Use an application load balancer to distribute the load across the two EC2 instances.
- B. Create an Amazon machine image AMI of the web application. Use the AMI to launch a second EC2 on demand instance. Use Amazon Route 53 weighted routing to distribute the load across the two EC2 instances.
- C. Create an AWS Lambda function to stop the EC2 instance and change the instance type. Create an Amazon CloudWatch alarm to invoke the Lambda function when CPU utilization is more than 75%.
- D. Create an Amazon machine image AMI of the web application. Apply the AMI to a launch template. Create an autoscaling group that includes the launch template. Configure the launch template to use a spot fleet. Attach an application load balancer to the autoscaling group. ✅

---

**7. A company is developing a file sharing application that will use an Amazon S3 bucket for storage. The company wants to serve all the files through an Amazon CloudFront distribution. The company does not want the files to be accessible through direct navigation to the S3 URL. What should a solutions architect do to meet these requirements?**
- A. Write individual policies for each S3 bucket to grant read permission for only CloudFront access.
- B. Create an IM user. Grant the user read permission to objects in the S3 bucket. Assign the user to CloudFront.
- C. Write an S3 bucket policy that assigns the CloudFront distribution ID as the principle and assigns the target S3 bucket as the Amazon resource name ARN.
- D. Create an origin access identity OI. Assign the OI to the CloudFront distribution. Configure the S3 bucket permissions so that only the OI has read permission. ✅

---

**8. Organizers for a global event want to put daily reports online as static HTML pages. The pages are expected to generate millions of views from users around the world. The files are stored in an Amazon S3 bucket. A solutions architect has been asked to design an efficient and effective solution. Which action should the solutions architect take to accomplish this?**
- A. Generate pre-signed URLs for the files.
- B. Use cross region replication to all regions.
- C. Use the geoproximity feature of Amazon Route 53.
- D. Use Amazon CloudFront with the S3 bucket as its origin. ✅

---

**9. A company wants to migrate an on- premises data center to AWS. The data center hosts an SFTP server that stores its data on an NFS-based file system. The server holds 200 GB of data that needs to be transferred. The server must be hosted on an Amazon EC2 instance that uses an Amazon Elastic file system, Amazon EFS file system. Which combination of steps should a solutions architect take to automate this task? Choose two.**
- A. Launch the EC2 instance into the same availability zone as the EFS file system.
- B. Install an AWS data sync agent in the on premises data center. ✅
- C. Create a secondary Amazon elastic block store Amazon EBS volume on the EC2 instance for the data.
- D. Manually use an operating system copy command to push the data to the EC2 instance.
- E. Use AWS data sync to create a suitable location configuration for the on- premises SFTP server. ✅

---

**10. A company hosts a containerized web application on a fleet of on- premises servers that process incoming requests. The number of requests is growing quickly. The on-remises servers cannot handle the increased number of requests. The company wants to move the application to AWS with minimum code changes and minimum development effort. Which with the least operational overhead?**
- A. Use AWS Fargate on Amazon Elastic Container Service Amazon ECS to run the containerized web application with service autoscaling. Use an application load balancer to distribute the incoming requests. ✅
- B. Use two Amazon EC2 instances to host the containerized web application. Use an application load balancer to distribute the incoming requests.
- C. Use AWS Lambda with a new code that uses one of the supported languages. Create multiple Lambda functions to support the load. Use Amazon API gateway as an entry point to the Lambda functions.
- D. Use a high performance computing HPC solution such as AWS parallel cluster to establish an HPC cluster that can process the incoming requests at the appropriate scale.

---

**11. As part of budget planning, management wants a report of AWS build items listed by user. The data will be used to create department budgets. A solutions architect needs to determine the most efficient way to obtain this report information. Which solution meets these requirements.**
- A. Run a query with Amazon Athena to generate the report.
- B. Create a report in cost explorer and download the report. ✅
- C. Access the bill details from the billing dashboard and download the bill.
- D. Modify a cost budget in AWS budgets to alert with Amazon simple email service. Amazon SCES.

---

**12. A company hosts its web application on AWS using seven Amazon EC2 instances. The company requires that the IP addresses of all healthy EC2 instances be returned in response to DNS queries. Which policy should be used to meet this requirement?**
- A. A simple routing policy. B latency routing policy. C multialue routing policy.
- D. Geoloccation routing policy.

---

**13. A company runs analytics software on Amazon EC2 instances. The software accepts job requests from users to process data that has been uploaded to Amazon S3. Users report that some submitted data is not being processed. Amazon CloudWatch reveals that the EC2 instances have a consistent CPU utilization at or near 100%. The company wants to improve system performance and scale the system based on user load. What should a solutions architect do to meet these requirements?**
- A. Create a copy of the instance. Place all instances behind an application load balancer.
- B. Create an S3 VPC endpoint for Amazon S3. Update the software to reference the endpoint.
- C. Stop the EC2 instances. Modify the instance type to one with a more powerful CPU and more memory. Restart the instances. Doute incoming requests to Amazon simple Q service. Amazon SQS. Configure an EC2 autoscaling group based on Q size. Update the software to read from the queue.

---

**14. A solutions architect needs to design a highly available application consisting of web application and database tiers. HTTPS content delivery should be as close to the edge as possible with the least delivery time. Which solution meets these requirements and is most secure?**
- A. Configure a public application load balancer ALB with multiple redundant Amazon EC2 instances in public subnets. Configure Amazon CloudFront to deliver HTTPS content using the public ALB as the origin.
- B. Configure a public application load balancer with multiple redundant Amazon EC2 instances in private subnets. Configure Amazon CloudFront to deliver HTTPS content using the EC2 instances as the origin.
- C. Configure a public application load Amazon EC2 instances in private subnets. the origin. ✅
- D. Configure a public redundant Amazon EC2 instances in public subnets. Configure Amazon CloudFront to deliver HTTPS content using the EC2 instances as the origin.

---

**15. A company has a multi-tier application that runs six front-end web servers in an Amazon EC2 autoscaling group in a single availability zone behind an application load balancer ALB. A solutions architect needs to modify the infrastructure to be highly available without modifying the application. Which architecture should the solutions architect choose that provides high availability?**
- A. Create an autoscaling group that uses three instances across each of two regions.
- B. Modify the autoscaling group to use three instances across each of two availability zones. ✅
- C. Create an autoscaling template that can be used to quickly create more instances in another region.
- D. change the ALB in front of the Amazon EC2 instances in a roundrobin configuration to balance traffic to the web tier.

---

**16. A company's website provides users with downloadable historical performance reports. The website needs a solution that will scale to meet the company's website demands globally. The solution should be cost-effective, limit the provisioning of infrastructure resources, and provide the fastest possible response time. Which combination should a solutions architect recommend to meet these requirements?**
- A. Amazon CloudFront and Amazon S3 ✅
- B. AWS Lambda and Amazon Dynamo DB.
- C. Application load balancer with Amazon EC2 autoscaling.
- D. Amazon Route 53 with internal application load balancers.

---

**17. A company uses 50 tab of data for reporting. The company wants to move this data from on premises to AWS. A custom application in the company's data center runs a weekly data transformation job. The company plans to pause the application until the data transfer is complete and needs to begin the transfer process as soon as possible. The data center does not have any available network bandwidth for additional workloads. A solution's architect must transfer the data and must configure the transformation job to continue to run in the AWS cloud. Which solution will meet these requirements with the least operational overhead?**
- A. Use AWS data sync to move the data. Create a custom transformation job by using AWS Glue.
- B. Order an AWS Snow Cone device to move the data. Deploy the transformation application to the device.
- C. Order an AWS Snowball Edge storage optimized device. Copy the data to the device. Create a custom transformation job by using AWS Glue. ✅
- D. Order an AWS Snowball Edge Storage Optimized device that includes Amazon EC2 compute. Copy the data to the device. Create a new EC2 instance on AWS to run the transformation application.

---

**18. A company is preparing a new data platform that will ingest real-time streaming data from multiple sources. The company needs to transform the data before writing the data to Amazon S3. The company needs the ability to use SQL to query the transformed data. Which solutions will meet these requirements?**
- A. Choose two. Hey, use Amazon Kinesis data streams to stream the data. Use Amazon Kinesis data analytics to transform the data. Use Amazon Kinesis data fire hose to write the data to Amazon S3. Use Amazon Athena to query the transformed data from Amazon S3. ✅
- B. Use Amazon manage streaming for Apache Kafka, Amazon MSK to stream the data. Use AWS Glue to transform the data and to write the data to Amazon S3. Use Amazon Athena to query the transformed data from Amazon S3. ✅
- C. Use AWS database migration service AWSDMS to ingest the data. Use Amazon EMR to transform the data and to write the data to Amazon S3. Use Amazon Athena to query the transformed data from Amazon S3.
- D. Use Amazon manage streaming for Apache Kafka, Amazon MSK to stream the data. Use Amazon Kinesis data analytics to to Amazon S3. Use the Amazon RDS query editor to query the transformed data from Amazon S3.
- E. Use Amazon Kinesis data streams to stream the data. Use AWS Glue to transform the data. Use Amazon Kinesis data fire hose to write the data from Amazon S3.

---

**19. A company needs to review its AWS cloud deployment to ensure that its Amazon S3 buckets do not have unauthorized configuration changes. What should a solutions architect do to accomplish this goal?**
- A. Turn on AWS Config with the appropriate rules. ✅
- B. Turn on AWS Trusted Advisor with the appropriate checks.
- C. Turn on Amazon Inspector with the appropriate assessment template.
- D. Turn on Amazon S3 server access logging. Configure Amazon Event Bridge. Amazon Cloud Watch events.

---

**20. A company is designing a cloud communications platform that is driven by APIs. The application is hosted on Amazon EC2 instances behind a network load balancer NLB. The company uses Amazon API gateway to provide external users with access to the application through APIs. The company wants to protect the platform against web exploits like SQL injection and also wants to detect and mitigate large sophisticated DOS attacks. Which combination of solutions provides the most protection? Choose two.**
- A. Use AWS WAF to protect the NLB.
- B. Use AWS Shield Advanced with the NLB. ✅
- C. Use AWS WAF to protect Amazon API gateway. ✅
- D. Use Amazon Guard Duty with AWS Shield Standard.
- E. Use AWS Shield Standard with Amazon API Gateway.

---

**21. A company has a serverless website with millions of objects in an Amazon S3 bucket. The company uses the S3 bucket as the origin for an Amazon CloudFront distribution. The company did not set encryption on the S3 bucket before the objects were loaded. A solution's architect needs to enable encryption for all existing objects and for all objects that are added to the S3 bucket in the future. Which solution will meet these requirements with the least amount of effort. Create a new S3 bucket. Turn on the default encryption settings for the new S3 bucket. Download all existing objects to temporary local storage.**
- A. Upload the objects to the new S3 bucket.
- B. Turn on the default encryption settings for the S3 bucket. Use the S3 inventory feature to create a CSV file that lists the unencrypted objects. Run an S3 batch operations job that uses the copy command to encrypt those objects. ✅
- C. Create a new encryption key by using AWS key management service. AWSKMS. Change the settings on the S3 bucket to use serverside encryption with AWSKMS managed encryption keys. S SSKMS. Turn on versioning for the S3 bucket.
- D. Navigate to Amazon S3 in the AWS management console. Browse the S3 buckets objects. Sort by the encryption field. Select each unencrypted object. Use the modify button to apply default encryption settings to every unencrypted object in the S3 bucket.

---

**22. A company runs a web-based portal that provides users with global breaking news, local alerts, and weather updates. The portal delivers each user a personalized view by using a mixture of static and dynamic content. Content is served over HTTPS through an API server running on an Amazon EC2 instance behind an application load balancer ALB. The company wants the portal to provide this content to its users across the world as quickly as possible. How should a solutions architect design the application to ensure the least amount of latency for all users?**
- A. Deploy the application stack in a single AWS region. Use Amazon CloudFront to serve all static and dynamic content by specifying the ALB as an origin. ✅
- B. Deploy the application stack in two AWS regions. Use an Amazon Route 53 latency routing policy to serve all content from the ALB in the closest region.
- C. Deploy the application stack in a single AWS the static content. Serve the dynamic content directly from the ALB.
- D. Deploy the application stack in two AWS regions. Use an Amazon Route 53 geoloccation routing policy to serve all content from the ALB in the closest region.

---

**23. A solutions architect is designing a VPC with public and private subnets. The VPC and subnets use IPv4 CID blocks. There is one public subnet and one private subnet in each of three availability zones. AS for high availability. An internet gateway is used to provide internet access for the public subnets. The private subnets require access to the internet to allow Amazon EC2 instances to download software updates. What should the solutions architect do to enable internet access for the private subnets?**
- A.  ✅
- B. Create three NAT instances, one for each private subnet in each
- C. Create a second internet gateway on one of the private subnets. Update the route table for the private subnets that forward nonVPC traffic to the private internet gateway.
- D. Create an egressonly internet gateway on one of the public subnets. Update the route table for the private subnets that forward nonVPC traffic to the egressonly internet gateway.

---

**24. A company has an application that runs on Amazon EC2 instances and uses an Amazon Aurora database. The EC2 instances connect to the database by using usernames and passwords that are stored locally in a file. The company wants to minimize the operational overhead of credential management. What should a this goal?**
- A. Use AWS Secrets Manager. Turn on automatic rotation. ✅
- B. Use AWS Systems Manager parameter store. Turn on automatic rotation.
- C. Create an Amazon S3 bucket to store objects that are encrypted with an AWS key management service. AWSKMS encryption key. Migrate the credential file to the S3 bucket. Point the application to the S3 bucket.
- D. Create an encrypted Amazon Elastic Block Store. Amazon EBS volume for each EC2 instance. Attach the new EBS volume to each EC2 instance. Migrate the credential file to the new EBS volume. Point the application to the new EBS volume.

---

**25. A solutions architect is using Amazon S3 to design the storage architecture of a new digital media application. The media files must be resilient to the loss of an availability zone. Some files are accessed frequently while other files are rarely accessed in an unpredictable pattern. The solutions architect must minimize the costs of storing and retrieving the media files. Which storage option meets these requirements?**
- A. S3 standard
- B. S3 Intelligent-Tiering ✅
- C. S3 standard infrequent access S3 standard IIA
- D. S3 One Zone infrequent access S3 One Zone IIA.

---

**26. A company has an e-commerce checkout workflow that writes an order to a database and calls a service to process the payment. Users are experiencing timeouts during the checkout process. When users resubmit the checkout form, multiple unique orders are created for the same desired transaction. How should a solutions architect ref actor this workflow to prevent the creation of multiple orders?**
- A. Configure the web application to send an order message to Amazon Kinesis data fire hose. Set the payment service to retrieve the message from Kinesis data fire hose and process the order.
- B. Create a rule in AWS CloudTrail to invoke an AWS Lambda function based on the logged application path request. Use Lambda to query the database. Call the payment service and pass in the order information.
- C. Store the order in the database. Send a message that includes the order number to Amazon simple notification service. Amazon SNS. Set the payment service to pull Amazon SNS. retrieve the message and process the order. De store the order in the database. Send a message that includes the order number to an Amazon simple Q service. Amazon SQS FIFOQ. Set the payment service to retrieve the message and process the order. Delete the message from the queue.

---

**27. A research laboratory needs to process approximately 8 tab of data. The laboratory requires submillisecond latencies and a minimum throughput of 6Gbps for the storage subsystem. Hundreds of Amazon EC2 instances that run Amazon Linux will distribute and process the data. Which solution will meet the performance requirements?**
- A. A create an Amazon FSX for net app on tap file system. Set each volume tiering policy to all. Import the raw data into the file system. Mount the file system on the EC2 instances.
- B. Create an Amazon S3 bucket to store the raw data. Create an Amazon FSX for Lustre file system that uses persistent SSD storage. Select the option to import data from and export data to Amazon S3. Mount the file system on the EC2 instances. ✅
- C. Create an Amazon S3 bucket to store the raw data. Create an Amazon FSX for Luster file system that uses persistent HDD storage. Select the option to import data from and export data to Amazon S3. Mount the file system on the EC2 instances.
- D. Create an Amazon FSX for NetApp on tap file system. Set each volume's taring policy to none. Import the raw data into the file system. Mount the file system on the EC2 instances.

---

**28. A company is building a web-based application running on Amazon EC2 instances in multiple availability zones. The web application will provide access to a repository of text documents totaling about 900 terabytes in size. The company anticipates that the web application will experience periods of high demand. A solutions architect must ensure that the storage component for the text documents can scale to meet the demand of the application at all times. The company is concerned about the overall cost of the solution. Which storage solution meets these requirements most cost effectively?**
- A. Amazon Elastic Block Store, Amazon EBS.
- B. Amazon Elastic File System, Amazon EFS.
- C. Amazon Open Search Service, Amazon Elastic Search Service.
- D. Amazon S3. ✅

---

**29. A solutions architect has created a new AWS account and must secure AWS account root user access. Which combination of actions will accomplish this?**
- A. Choose two. Ensure the root user uses a strong password. B enable multiffactor authentication to the root user. ✅
- C. Store root user access keys in an encrypted Amazon S3 bucket.
- D. Add the root user to a group containing administrative permissions.
- E. Apply the required permissions to the root user with an inline policy document.

---

**30. A company is building a new dynamic ordering website. The company wants to minimize server maintenance and patching. The website must be highly available and must scale read and write capacity as quickly as possible to meet changes in user demand. Host static content in Amazon S3. Host dynamic content by using Amazon API gateway and AWS Lambda. Use Amazon DynamoDB with ondemand capacity for the database.**
- A. Configure Amazon CloudFront to deliver the website content. ✅
- B. Host static content in Amazon S3. Host Aurora with Aurora Autoscaling for the deliver the website content.
- C. Host all the website content on Amazon EC2 instances. Create an autoscaling group to scale the EC2 instances. Use an application load balancer to distribute traffic. Use Amazon Dynamo DB with provisioned write capacity for the database.
- D. Host all the website content on Amazon EC2 instances. Create an autoscaling group to scale the EC2 instances. Use an application load balancer to distribute traffic. Use Amazon Aurora with Aurora Autoscaling for the database.

---

**31. A reporting team receives files each day in an Amazon S3 bucket. The reporting team manually reviews and copies the files from this initial S3 bucket to an analysis S3 bucket each day at the same time to use with Amazon Quicksite. Additional teams are starting to send more files in larger sizes to the initial S3 bucket. The reporting team wants to move the files automatically analysis S3 bucket as the files enter the initial S3 bucket. The reporting team also wants to use AWS Lambda functions to run pattern matching code on the copied data. In addition, the reporting team wants to send the data files to a pipeline in Amazon SageMaker pipelines. What should a solutions architect do to meet these requirements with the least operational overhead?**
- A. Create a lambda function to copy the files to the analysis S3 bucket. Create an S3 event notification for the analysis S3 bucket. Configure Lambda and SageMaker pipelines as destinations of the event notification. Configure S3 object created put as the event type.
- B. Create a Lambda function to copy the files to the analysis S3 bucket. Configure the analysis S3 bucket to send event notifications to Amazon Event Bridge. Amazon CloudWatch events. Configure an object created rule in Event Bridge. CloudWatch events. Configure Lambda and SageMaker pipelines as targets for the rule.
- C. Configure S3 replication between the S3 buckets. Create an S3 event notification for the analysis S3 bucket. Configure Lambda and SageMaker pipelines as destinations of the event notification. Configure S3 object created. Put as the event type.
- D. Configure S3 replication between the S3 buckets. Configure the analysis S3 bucket to send event notifications to Amazon event bridge. Amazon CloudWatch events. Configure an object created rule in event bridge. CloudWatch events. as targets for the rule. ✅

---

**32. A social media company allows users to upload images to its website. The website runs on Amazon EC2 instances. During upload requests, the website resizes the images to a standard size and stores the resized images in Amazon S3. Users are experiencing slow upload requests to the website. The company needs to reduce coupling within the application and improve website performance. A solutions architect must design the most operationally efficient process for image uploads. Which combination of actions should the solutions architect take to meet these requirements?**
- A. Choose two. A configure the application to upload images to S3 Glacier.
- B. Configure the web server to upload the original images to Amazon S3.
- C. Configure the application to upload images directly from each user's browser to Amazon S3 through the use of a pre-signed URL. ✅
- D. Configure S3 event notifications to invoke an AWS Lambda function when an image is uploaded. Use the function to resize the image. ✅
- E. Create an Amazon event bridge Amazon CloudWatch events rule that invokes an AWS Lambda function on a schedule to resize uploaded images.

---

**33. A company is developing an application in the AWS cloud. The application's HTTP API contains critical information that is published in Amazon API gateway. The critical information must be accessible from only a limited set of trusted IP addresses that belong to the company's internal network. Which solution will meet these requirements?**
- A. Set up an API gateway private integration to restrict access to a predefined set of IP addresses.
- B. Create a resource policy for the API that denies access to any IP address that is not specifically allowed. ✅
- C. Directly deploy the API in a private subnet. Create a network ACL. Set up rules to allow the traffic from specific IP addresses.
- D. Modify the security group that is attached to API gateway to allow inbound traffic from only the trusted IP addresses.

---

**34. A company needs to migrate a legacy application from an on- premises data center to the AWS cloud because of hardware capacity constraints. The application runs 24 hours a day, 7 days a week. The application's database storage continues to grow over time. meet these requirements most cost effectively?**
- A. Migrate the application layer to Amazon EC2 spot instances. Migrate the data storage layer to Amazon S3. ✅
- B. Migrate the application layer to Amazon EC2 reserved instances. Migrate the data storage layer to Amazon RDS on demand instances.
- C. Migrate the application layer to Amazon EC2 reserved instances. Migrate the data storage layer to Amazon Aurora reserved instances.
- D. Migrate the application layer to Amazon EC2 on demand instances. RDS reserved instances.

---

**35. A company has an application that places hundreds of CSV files into an Amazon S3 bucket every hour. The files are 1 GBTE in size. Each time a file is uploaded, the company needs to convert the file to Apache parquet format and place the output file into an S3 bucket. Which solution will meet these requirements with the least operational overhead?**
- A. Create an AWS Lambda function to download the CSV files. Convert the files to paret format and place the output files in an S3 bucket. Invoke the Lambda function for each S3 put event.
- B. Create an Apache Spark job to read the CSV files. Convert the files to paret format and place the output files in an S3 bucket. Create an AWS Lambda function for each S3 put event to invoke the Spark job.
- C. Create an AWS glue table and an AWS glue crawler for the S3 bucket where the application places the CSV files. Schedule an AWS Lambda function to periodically use Amazon Athena to query the AWS Glue table. Convert the query results into paret format and place the output files into an S3 bucket.
- D. Create an AWS Glue extract. Transform and load ETL job to convert the CSV files to paret format and place the output files into an S3 bucket. Create an AWS Lambda function for each S3 put event to invoke the ETL job. ✅

---

**36. A company is building an e-commerce web application on AWS. The application sends information about new orders to an Amazon API gateway rest API to process. The company wants to ensure that orders are processed in the order that they are received. Which solution will meet these requirements?**
- A. Use an API gateway integration to publish a message to an Amazon simple notification service. Amazon SNS topic when the application receives an order. Subscribe an AWS Lambda function to the topic to perform processing.
- B. Use an API gateway integration to send a message to an Amazon simple Q service. Amazon SQS FIFOQ when the application receives an order. Configure the SQS FIFO Q to invoke an AWS Lambda function for processing. ✅
- C. Use an API gateway authorizer to block any requests while the application processes an order.
- D. Use an API gateway integration to send a Amazon SQS standard Q when the application receives an order. Configure the SQS standard Q to invoke an AWS Lambda function for processing.

---

**37. A company is designing a shared storage solution for a gaming application that is hosted in the AWS cloud. The company needs the ability to use SMB clients to access data. The solution must be fully managed. Which AWS solution meets these requirements?**
- A. Create an AWS data sync task that shares the data as a mountable file system. Mount the file system to the application server.
- B. Create an Amazon EC2 Windows instance. Install and configure a Windows fileshare role on the instance. Connect the application server to the fileshare.
- C. Create an Amazon FSX for Windows file server file system. Attach the file system to the origin server. Connect the application server to the file system. ✅
- D. Create an Amazon S3 bucket. Assign an IM role to the application to grant access to the S3 bucket. Mount the S3 bucket to the application server.

---

**38. A solutions architect needs to design a system to store client case files. The files are core company assets and are important. The number of files will grow over time. The files must be simultaneously accessible from multiple application servers that run on Amazon EC2 instances. The solution must have built-in redundancy. Which solution meets these requirements?**
- A. Amazon Elastic File System, Amazon EFS. ✅
- B. Amazon Elastic Block Store, Amazon EBS. This is an incorrect solution. Amazon EBS provides block level storage volumes that are designed to be attached to a single EC2 instance. You cannot simultaneously mount a single EBS volume to multiple EC2 instances. This fails the core requirement of simultaneous accessibility.
- C. Amazon S3 Glacier deep archive. This is an incorrect solution. Amazon S3 Glacier deep archive is a lowcost storage class designed for long-term data archiving where retrieval times are in hours. It is not suitable for files that need to be accessed by an application in near real time.
- D. AWS backup. This is an incorrect solution. AWS backup is a service for centralizing and automating data backup across AWS services. It is a service for protecting data, not a primary storage service for a running application to access files. Therefore, the correct solution is a Amazon elastic file system, Amazon EFS.

---

**39. A company has a Microsoft.NET application that runs on an on- premises Windows server. The application stores data by using an Oracle database standard edition server. The company is planning a migration to AWS and wants to minimize development changes while moving the application. The AWS application environment should be highly available. Which combination of actions should the company take to meet these requirements?**
- A. Choose two. a refactor the application as serverless with AWS Lambda functions running .NET Core.
- B. Rehost the application in AWS elastic beantoalk with the net platform in a multi-AZ deployment. ✅
- C. Replatform the application to run on Amazon EC2 with the Amazon Linux Amazon machine image AMI.
- D. Use AWS database migration service AWSDMS to migrate from the Oracle database to Amazon Dynamo DB in a multi-AZ deployment. EU's AWS database migration Oracle on Amazon RDS in a multi-AZ deployment.

---

**40. A company has a service that produces event data. The company wants to use AWS to process the event data as it is received. The data is written in a specific order that must be maintained throughout processing. The company wants to implement a solution that minimizes operational overhead. How should a solutions architect accomplish this?**
- A. Create an Amazon simple Q service. Amazon SQS FIFOQ to hold messages. Set up an AWS Lambda function to process messages from the queue. ✅
- B. Create an Amazon simple notification service Amazon SNS topic to deliver notifications containing payloads to process. Configure an AWS Lambda function as a subscriber.
- C. Create an standard Q to hold messages. Set up an AWS Lambda function to process messages from the queue independently.
- D. Create an Amazon simple notification service. process. Configure an Amazon simple Q service. Amazon SQS Q as a subscriber.

---

**41. A company has an e-commerce company hosts its analytics application in the AWS cloud. The application generates about 300 megabytes of data each month. The data is stored in JSON format. The company is evaluating a disaster recovery solution to back up the data. The data must be accessible in milliseconds if it is needed and the data must be kept for 30 days. Which solution meets these requirements most cost effectively?**
- A. Amazon open search service, Amazon Elastic Search Service,
- B. Amazon S3 Glacier
- C. Amazon S3 Standard ✅
- D. Amazon RDS for PostgreSQL.

---

**42. A company tracks customer satisfaction by using surveys that the company hosts on its website. The surveys sometimes reach thousands of customers every hour. Survey results are currently sent in email messages to the company so company employees can manually review results and assess customer sentiment. The company wants to automate the customer survey process. Survey results must be available for the previous 12 months. Which solution will meet these requirements in the most scalable way?**
- A. Send the survey results data to an Amazon API gateway endpoint that is connected to an Amazon simple Q service, Amazon SQSQ. Create an AWS Lambda function to pull the SQSQ. Call Amazon comprehend for sentiment analysis and save the results to an Amazon DynamoDB table. Set the TTL for all records to 365 days in the future. ✅
- B. Send the survey results data to an API that is running on an Amazon EC2 instance. Configure the API to store the survey results as a new record in an Amazon DynamoDB table. Call Amazon Comprehend for sentiment analysis and save the results in a second Dynamo DB table. Set the TTL for all records to 365 days in the future.
- C. Write the survey results data to an Amazon S3 bucket. Use S3 event notifications to invoke an AWS Lambda function to read the data and call Amazon recognition for sentiment analysis. Store the sentiment analysis results in a second S3 bucket. Use S3 life cycle policies on each bucket to expire objects after 365 days. Desend the survey results data to an Amazon API gateway endpoint that is connected to an Amazon simple Q service, Amazon SQSQ. Configure the SQSQ to invoke an AWS Lambda function that calls Amazon Lex for sentiment analysis and saves the results to an Amazon DynamoDB 365 days in the future.

---

**43. A company has a dynamic web application hosted on two Amazon EC2 instances. The company has its own SSL certificate which is on each instance to perform SSL termination. There has been an increase in traffic recently and the operations team determined that SSL encryption and decryption is causing the compute capacity of the web servers to reach their maximum limit. What should a solutions architect do to increase the application's performance?**
- A. Create a new SSL certificate using AWS certificate manager ACM. Install the ACM certificate on each instance.
- B. Create an Amazon S3 bucket. Migrate the SSL certificate to the S3 bucket. Configure the EC2 instances to reference the bucket for SSL termination.
- C. Create another EC2 instance as a proxy server. Migrate the SSL certificate to the new instance and configure it to direct connections to the existing EC2 instances.
- D. Import the SSL certificate into AWS certificate manager ACM. Create an application load balancer with an HTTPS listener that uses the SSL certificate from ACM. ✅

---

**44. A company stores data in an Amazon Aurora Postgrqld DB cluster. The company must store all the data for 5 years and must delete all the data after 5 years. The company also must indefinitely keep audit logs of actions that are performed within the database. Currently, the company has automated backups configured for Aurora. Which combination of steps should a solutions architect take to meet these requirements?**
- A. Choose two. A take a manual snapshot of the DB cluster. B create a life cycle policy for the automated backups. C configure automated backup retention for 5 years.
- D. Configure an Amazon Cloud Watch logs export for the DB cluster. ✅
- E. Use AWS backup to take the backups and to keep the backups for 5 years. ✅

---

**45. A company is reviewing a recent migration of a three- tier application to a VPC. The security team discovers that the principle of lease privilege is not being applied to Amazon EC2 security group ingress and egress rules between the application tiers. What should a solutions architect do to correct this issue?**
- A. Create security group rules using the instance ID as the source or destination.
- B. Create security group rules using the security group ID as the source or destination. ✅
- C. Create security group rules using the VPC blocks as the source or destination.
- D. subnet CI blocks as the source or destination.

---

**46. An application running on an Amazon EC2 instance in VPCA needs to access files in another EC2 instance in VPCB. Both VPCs are in separate AWS accounts. The network administrator needs to design a solution to configure secure access to EC2 instance in VPCB from VPCA. The connectivity should not have a single point of failure or bandwidth concerns. Which solution will meet these requirements?**
- A. Set up a VPC pairing connection between VPCA and VPCB. ✅
- B. Set up VPC gateway endpoints for the EC2 instance running in VPCB.
- C. Attach a virtual private gateway to VPCB and setup routing from VPCA.
- D. Create a private virtual interface VIF for the EC2 instance running in VPCB and add appropriate routes from VPCA.

---

**47. A medical company wants to perform transformations on a large amount of clinical trial data that comes from several customers. The company must extract the data from a relational database that contains the customer data. Then the company will transform the data by using a series of complex rules. The company will load the data to Amazon S3 when the transformations are complete. All data must be encrypted where it is processed before the company stores the data in Amazon S3. All data must be encrypted by using customer specific keys. Which solution will meet these requirements with the least amount of operational effort?**
- A. Create one AWS glue job for each customer. Attach a security configuration to each job that uses serverside encryption with Amazon S3 managed keys SSE S3 to encrypt the data.
- B. Create one Amazon EMR cluster for configuration to each cluster that uses client side encryption with a custom client side root key cse custom to encrypt the data.
- C. Create one AWS glue job for each customer. Attach a security client side encryption with AWS KMS managed keys cks to encrypt the data. ✅
- D. Create one Amazon EMR cluster for each customer. Attach a security configuration to each cluster that uses serverside encryption with AWS KMS keys s to encrypt the data.

---

**48. A company's compliance team needs to move its file shares to AWS. The shares run on a Windows Server SMB file share. A self-managed on premises active directory controls access to the files and folders. The company wants to use Amazon FSX for Windows File Server as part of the solution. The company must ensure that the on- premises active directory groups restrict access to the FSX for Windows File Server SMB compliance shares, folders, and files. After the move to AWS, the company has created an FSX for Windows file server file system. Which solution will meet these requirements?**
- A. Create an Active Directory connector to connect to the Active Directory. Map the Active Directory groups to IM groups to restrict access.
- B. Assign a tag with a restrict tag key and a compliance tag value. Map the Active Directory groups to IM groups to restrict access.
- C. Create an IM service linked role that is linked directly to FSX for Windows file server to restrict access.
- D. Join the file system to the active directory to restrict access. ✅

---

**49. A company needs to run a critical application on AWS. The company needs to use Amazon EC2 for the applications database. The database must be highly available and must fail over automatically if a disruptive event occurs. Which solution will meet these Launch two EC2 instances, each in a different availability zone in the same AWS region. Install the database on both EC2 instances. Configure the EC2 instances as a cluster.**
- A. Set up database replication. ✅
- B. Launch an EC2 instance in an availability zone. Install the database on the EC2 instance. Use an Amazon machine image AMI to back up the data. Use AWS Cloud Formation to automate provisioning of the EC2 instance if a disruptive event occurs.
- C. Launch two EC2 instances, each in a different AWS region. Install the database on both EC2 instances. Set up database replication. Fail over the database to a second region.
- D. Launch an EC2 instance in an availability zone. Install the database on the EC2 instance. Use an Amazon machine image AMI to back up the data. Use EC2 automatic recovery to recover the

---

**50. A company runs an e-commerce application on Amazon EC2 instances behind an application load balancer. The instances run in an Amazon EC2 autoscaling group across multiple availability zones. The autoscaling group scales based on CPU utilization metrics. The e-commerce application stores the transaction data in a MySQL 8.0 database that is hosted on a large EC2 instance. The database's performance degrades quickly as application load increases. The application handles more read requests than write transactions. The company wants a solution that will automatically scale the database to meet the demand of unpredictable read workloads while maintaining high availability. Which solution will meet these requirements?**
- A. Use Amazon Redshift with a single node for leader and compute functionality.
- B. Use Amazon RDS with a single A deployment. Configure Amazon RDS to add reader instances in a different availability zone.
- C. Use Amazon Aurora with a multi-AZ deployment. Configure Aurora autoscaling with Aurora replicas. ✅
- D. Use Amazon Elastic for me with EC2 spot instances.

---

**51. A company has an application that runs on an Amazon Elastic Kubernetes service Amazon EKS cluster on Amazon EC2 instances. The application has a UI that uses Amazon DynamoDB and data services that use Amazon S3 as part of the application deployment. The company must ensure that the EKS pods for the UI can access only Amazon DynamoDB and that the EKS pods for the data services can access only Amazon S3. The company uses AWS identity and access management IM. Which solution meals these requirements?**
- A. Create separate IM policies for Amazon S3 and DynamoDB access with the required permissions. Attach both IM policies to the EC2 instance profile. Use role-based access control RBAC to control access to Amazon S3 or DynamoDB for the respective EKS pods. ✅
- B. Create separate IM policies for Amazon S3 and DynamoDB access with the required permissions. Attach the Amazon S3 IM policy directly to the EKS pods for the data services and the DynamoDB policy to the EKS pods for the UI.
- C. Create separate Kubernetes service accounts for the UI and data services to assume an IM role. Attach the Amazon's three full access policy to the data services account and the Amazon DynamoDB full access policy to the UI service account.
- D. Create separate Kubernetes service accounts for the UI and data services to assume an IM role. Use IM RO for service accounts IRSA to provide access to the EKS pods for the UI to Amazon S3 and the EKS pods for the data services to DynamoDB.

---

**52. This brings us to option C which is the correct solution. It uses a feature called IM roles for service accounts IRSA which is the standard and most secure way to manage IM permissions for pods in an EKS cluster. The correct workflow is to create separate Kubernetes service accounts for the different parts of the application UI and data services. You then create separate IM roles each with a policy that grants access to only one service S3 or Dynamo DB. Finally, you associate these IM roles with the respective Kubernetes service accounts. This ensures that the UI pods can only assume the role with DynamoDB access and the data service pods can only assume the role with S3 access.**
- A. Therefore, the correct solution is
- C. Create separate Kubernetes service accounts for the UI and data services to assume an IM role. Attach the Amazon's three full access policy to the data services account and the Amazon DynamoDB full access policy to the UI service account. ✅

---

**53. A company uses Amazon S3 as its data lake. The company has a new partner that must use SFTP to upload data files. A solution's architect needs to implement a highly available SFTP solution that minimizes operational overhead. Which solution will meet these requirements?**
- A. Use AWS transfer family to configure an SFTP enabled server with a publicly accessible endpoint. Choose the S3 data lake as the destination. ✅
- B. Use Amazon S3 file gateway as an SFTP server. Expose the S3 file gateway endpoint URL to the new partner. Share the S3 file gateway endpoint with the new partner.
- C. Launch an Amazon EC2 instance in a private subnet in a VPN instruct the new partner to upload files to the EC2 instance by using a VPN. Run a cron job script on the EC2 instance to upload files to the S3 data lake.
- D. Launch Amazon EC2 instances in a private subnet in a VPC. Place a network load balancer NLB in front of the EC2 instances. Create an SFTP listener port for the NLB. Share the NLB host name with the new partner. Run a cron job script on the EC2 instances to upload files to the S3 data lake.

---

**54. A company wants to experiment with individual AWS accounts for its engineer team. The company wants to be notified as soon as the Amazon EC2 instance usage for a given month exceeds a specific threshold for each account. What should a solutions architect do to meet this requirement most cost-effectively?**
- A. Use cost explorer to create a daily report of costs by service. Filter the report by EC2 instances. Configure cost explorer to send an Amazon simple email service. Amazon SCES notification when a threshold is exceeded.
- B. Use cost explorer to create a monthly report of costs by service. Filter the report by EC2 instances. Configure cost explorer to send an Amazon simple email service. Amazon SCES notification when a threshold is exceeded.
- C. Use AWS budgets to create a cost budget for each account. Set the period to monthly. Set the scope to EC2 instances. Set an alert threshold for the budget. Configure an Amazon simple notification service. Amazon SNS. topic to receive a notification when a threshold is exceeded. ✅
- D. Use AWS cost and usage reports to create a report with hourly granularity. Integrate the report data with Amazon Athena. Use Amazon Event Bridge to schedule an Athena query. Configure an Amazon simple notification service. Amazon SNS topic to receive a exceeded.

---

**55. A company stores its application logs in an Amazon CloudWatch logs log group. A new policy requires the company to store all application logs in Amazon Open Search Service, Amazon Elastic Search Service in near real time. Which solution will meet this requirement with the least operational overhead?**
- A. Configure a cloud watch log subscription to stream the logs to Amazon Open Search Service, Amazon Elastic Search Service. ✅
- B. Create an AWS Lambda function. Use the log group to invoke the function to write the logs to Amazon open search service. Amazon Elastic Search Service.
- C. Create an Amazon Kinesis data fire hose delivery stream. Configure the log group as the delivery stream sources. Configure Amazon Open Search Service. Amazon Elastic Search Service as the delivery streams destination.
- D. Install and configure Amazon Kinesis agent on each application server to deliver the logs to Amazon Kinesis data streams. Configure Kinesis data streams to deliver the logs to Amazon Open Search Service, Amazon Elastic Search Service.

---

**56. An application runs on an Amazon EC2 instance that has an elastic IP address in VPCA. The application requires access to a database in VPCB. Both VPCs are in the same AWS account. Which solution will provide the required access most securely?**
- A. Create a DB instance security group that allows all traffic from the public IP address of the application server in VPCA.
- B. Configure a VPC peering connection between VPCA and VPCB. ✅
- C. Make the DB instance publicly accessible. Assign a public IP address to the DB instance.
- D. Launch an EC2 instance with an elastic IP address into VPCB. Proxy all requests through the new EC2 instance.

---

**57. A solution's architect is implementing a document review application using an Amazon S3 bucket for storage. The solution must prevent accidental deletion of the documents and ensure that all versions of the documents are available. Users must be able to download, modify, and upload documents. Which combination of actions should be taken to meet these requirements?**
- A. Choose two. enable a readonly bucket ACL. B enable versioning on the bucket.
- C. Attach an IM policy to the bucket.
- D. Enable MFA delete on the bucket. ✅
- E. Encrypt the bucket using AWSKMS.

---

**58. A development team runs monthly resource inensive tests on its general purpose Amazon RDS for MySQL DB instance with performance insights enabled. The testing lasts for 48 hours once a month and is the only process that uses the database. The team wants to reduce the cost of running the tests without reducing the compute and memory attributes of the DB instance. Which solution meets these requirements most cost effectively. Stop the DB instance when tests are completed.**
- A. Restart the DB instance when required.
- B. Use an autoscaling policy with the DB instance to automatically scale when tests are completed.
- C. Create a snapshot when tests are completed. Terminate the DB instance and restore the snapshot when required. ✅
- D. Modify the DB instance to a lowcapacity instance when tests are completed. Modify the DB instance again when required.

---

**59. A company provides an API to its users that automates inquiries for tax computations based on item prices. The company experiences a larger number of inquiries during the holiday season only that cause slower response times. A solutions architect needs to design a solution that is scalable and elastic. What should the solutions architect do to accomplish this?**
- A. Provide an API hosted on an Amazon EC2 instance. The EC2 instance performs the required computations when the API request is made.
- B. Design a REST API using Amazon API gateway that accepts the item names. API gateway passes item names to AWS Lambda for tax computations. ✅
- C. Create an application load balancer that has two Amazon EC2 instances behind it. The EC2 instances will compute the tax on the received item names.
- D. Design a REST API using Amazon API gateway that connects with an API hosted on an Amazon EC2 instance. API gateway accepts and passes the item names to the EC2 instance for tax computations.

---

**60. A rapidly growing e-commerce company is running its workloads in a single AWS region. A solutions architect must create a disaster recovery DR strategy that includes a different AWS region. The company wants its database to be upto-date in the DR region with the least possible latency. The remaining infrastructure in the DR region needs to run at reduced capacity and must be able to scale up if necessary. Which solution will meet these requirements with the lowest recovery time objective RTO?**
- A. Use an Amazon Aurora global database with a pilot light deployment.
- B. Use an Amazon Aurora global database with a warm standby deployment. ✅
- C. Use an Amazon RDS multi-AZDB instance with a pilot light deployment.
- D. Use an Amazon RDS multi-AZDB instance with a warm standby deployment.

---

**61. A company needs to give a globally distributed development team secure access to the company's AWS resources in a way that complies with security policies. The company currently uses an on premises active directory for internal authentication. The company uses AWS organizations to manage multiple AWS accounts that support multiple projects. The company needs a solution to integrate with the existing infrastructure to provide centralized identity management and access control. Which solution will meet these requirements with the least operational overhead?**
- A. Set up AWS directory service to create an AWS managed Microsoft Active Directory on AWS. Establish a trust relationship with the on- premises active directory. Use IM routes that are assigned to Active Directory groups to access AWS resources within the company's AWS accounts.
- B. Create an IM user for each developer. Manually manage permissions for each IM user based on each user's involvement with each project. Enforce multiffactor authentication MFA as an additional layer of security.
- C. Use AD connector in AWS directory service to connect to the on premises active directory. Integrate AD connector with AWS IM identity center. Configure permission sets to give each AD group access to specific AWS accounts and resources. ✅
- D. Use Amazon Cognto to deploy an identity federation solution. Integrate the identity federation solution with the on- premises active directory. Use Amazon Cognito to provide access tokens for developers to access AWS accounts and resources.

---

**62. A financial company hosts a web application on AWS. The application uses an Amazon API gateway regional API endpoint to give users the ability to retrieve current stock prices. The company's security team has noticed an increase in the number of API requests. The security team is concerned that HTTP flood attacks might take the application offline. A solution's architect must design a solution to protect the application from this type of attack. Which solution meets these requirements with the least operational overhead?**
- A. Create an Amazon CloudFront distribution in front of the API gateway regional API endpoint with a maximum TTL of 24 hours.
- B. Create a regional AWS WAF web ACL with a ratebased rule. Associate the web ACL with the API gateway stage. ✅
- C. Use Amazon CloudWatch metrics to monitor the count metric and alert the security team when the predefined rate is reached.
- D. with Lambda at edge in front of the API gateway regional API endpoint. Create an AWS Lambda function to block requests from IP addresses that exceed the predefined rate.

---

**63. A company is implementing new data retention policies for all databases that run on Amazon RDSDB instances. The company must retain daily backups for a minimum period of 2 years. The backups must be consistent and restorable. Which solution should a solutions architect recommend to meet these requirements?**
- A. Create a backup vault in AWS backup to retain RDS backups. Create a new backup plan with a daily schedule and an expiration period of 2 years after creation. Assign the RDSDB instances to the backup plan. ✅
- B. Configure a backup window for the RDSDB instances for daily snapshots. Assign a snapshot retention policy of two years to each roads DB instance. Use Amazon data life cycle manager Amazon DM to schedule snapshot deletions.
- C. Configure database transaction logs to be automatically backed up to Amazon CloudWatch logs with an expiration period of 2 years.
- D. Configure an AWS database migration service. AWSDMS replication task. Deploy a replication instance and configure a change data capture CDC task to stream database changes to Amazon S3 as the target. Configure S3 life cycle policies to delete the snapshots after 2 years.

---

**64. An online gaming company is transitioning user data storage to Amazon DynamoDB to support the company's growing user base. The current architecture includes Dynamo DB tables that contain user profiles, achievements, and in-game transactions. The company needs to design a robust, continuously available and resilient DynamoDB architecture to maintain a seamless gaming experience for users. requirements most cost effectively?**
- A. Create DynamoDB tables in a single AWS region. Use ondemand capacity mode. Use global tables to replicate data across multiple regions.
- B. Use DynamoDB accelerator DAX to cache frequently accessed data. Deploy tables in a single AWS region and enable autoscaling. Configure cross region replication manually to additional regions.
- C. Create DynamoDB tables in multiple AWS regions. Use ondemand capacity mode. Use DynamoDB streams for cross region replication between regions.
- D. Use DynamoDB global tables for automatic multi-reion replication. Deploy tables in multiple AWS regions. Use provisioned capacity mode. Enable autoscaling. ✅

---

**65. A company runs an Oracle database on premises. As part of the company's migration to AWS, the company wants to upgrade the database to the most recent available version. The company also wants to set up disaster recovery DR for the database. The company needs to minimize the operational overhead for normal operations and DR setup. The company also needs to maintain access to the database's underlying operating system. requirements?**
- A. Migrate the Oracle database to an Amazon EC2 instance. Set up database replication to a different AWS region.
- B. Migrate the Oracle database to Amazon RDS for Oracle. Activate cross region automated backups to replicate the snapshots to another AWS region.
- C. Migrate the Oracle database to Amazon RDS custom for Oracle. Create a read replica for the database in another AWS region. ✅
- D. Migrate the Oracle database to Amazon RDS for Oracle. create a standby database in another availability zone.

---
