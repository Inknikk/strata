# SAA-C03 Real Exam Bank 1 (Q1-Q65)

**1. A bicycle sharing company is developing a multi-tier architecture to track the location of its bicycles during peak operating hours. The company wants to use these data points in its existing analytics platform. A solution's architect must determine the most viable multi-tier option to support this architecture. The data points must be accessible from the REST API. Which action meets these requirements for storing and retrieving location data?**
- A. Use Amazon Athena with Amazon S3
- B. Use Amazon API gateway with AWS Lambda.
- C. Use Amazon Quicksite with Amazon Redshift.
- D. Use Amazon API gateway with Amazon Kinesis data analytics. ✅

---

**2. A solution's architect needs to implement a solution to reduce a company's storage costs. All the company's data is in the Amazon S3 standard storage class. The company must keep all data for at least 25 years. Data from the most recent 2 years must be highly available and immediately retrievable. Which solution will meet these requirements?**
- A. Set up an S3 life cycle policy to transition objects to S3 Glacier Deep Archive immediately.
- B. Set up an S3 life cycle policy to transition objects to S3 Glacier Deep Archive after 2 years. ✅
- C. Use S3 Intelligent-Tiering. Activate the archiving option to ensure that data is archived in S3 Glacier deep archive.
- D. Set up an S3 life cycle policy to transition objects to S3 One Zone and frequent access. S3 One Zone IIA immediately and to S3 Glacier deep archive after two years.

---

**3. A company operates a food delivery service. Because of recent growth, the company's order processing system is experiencing scaling problems during peak traffic hours. The current architecture includes Amazon EC2 instances in an autoscaling group that collect orders from an application. A second group of EC2 instances in an autoscaling group fulfills the orders. The order collection process occurs quickly, but the order fulfillment process can take longer. Data must not be lost because of a scaling event. A solution's architect must ensure that the order collection process and the order fulfillment process can both scale adequately during peak traffic hours. Which solution will meet these requirements?**
- A. Use Amazon CloudWatch to monitor the CPU utilization metric for each instance in both autoscaling groups. Configure each autoscaling group's minimum capacity to meet its peak workload value.
- B. Use Amazon CloudWatch to monitor the CPU utilization metric for each instance in both autoscaling groups. Configure a CloudWatch alarm to invoke an Amazon simple notification service. Amazon SNS topic to create additional autoscaling groups on demand.
- C. Provision two Amazon simple Q service. Amazon SQSQs. Use one SQSQ for order collection. Use the second SQSQ for order fulfillment. Configure the EC2 instances to pull their respective cues. Scale the autoscaling groups based on notifications that the QES send.
- D. Provision two Amazon simple Q service Amazon SQSQs. Use one SQSQ for order collection. Use the second SQSQ for order fulfillment. Configure the EC2 instances to pull their respective cues. Scale the autoscaling groups based on the number of messages in each queue. ✅

---

**4. A company produces batch data that comes from different databases. The company also produces live stream data from network sensors and application APIs. The company needs to consolidate all the data into one place for business analytics. The company needs to process the incoming data and then stage the data in different Amazon S3 buckets. Teams will later run one-time queries and import the data into a business intelligence tool to show key performance indicators, KPIs. Which combination of steps will meet these requirements with the least operational overhead?**
- A. Choose two. Use Amazon Athena for one-time queries. Use Amazon Quicksite to create dashboards for KPIs. ✅
- B. Use Amazon Kinesis data analytics for one-time queries. Use Amazon Quicksite to create dashboards for KPIs.
- C. Create custom AWS Lambda functions to move the individual records from the databases to an Amazon Redshift cluster.
- D. Use an AWS Glue extract, transform, and load ETL job to convert the data into JSON format. Load the data into multiple Amazon Open Search Service. Amazon Elastic Search Service clusters.
- E. Use blueprints in AWS lake formation to identify the data that can be ingested into a data lake. Use AWS Glue to crawl the source, extract the data and load the data into Amazon S3 in Apache parquet format. ✅

---

**5. A company performs monthly maintenance on its AWS infrastructure. During these maintenance activities, the company needs to rotate the credentials for its Amazon RDS for MySQL databases across multiple AWS regions. Which solution will meet these requirements with the least operational overhead?**
- A. Store the credentials as secrets in AWS Secrets Manager. Use multi-reion secret replication for the required regions. Configure secrets manager to rotate the secrets on a schedule. ✅
- B. Store the credentials as secrets in AWS systems manager by creating a secure string parameter. Use multi-reion secret Configure systems manager to rotate the secrets on a schedule.
- C. Store the credentials in an Amazon S3 bucket that has serverside encryption SSE enabled. Use Amazon Event Bridge Amazon CloudWatch events to invoke an AWS Lambda function to rotate the credentials.
- D. Encrypt the credentials as secrets by using AWS key management service. AWS KMS multi-reion customer managed keys. Store the secrets in an Amazon DynamoDB global table. Use an AWS Lambda function to retrieve the secrets from DynamoDB. Use the RDS API to rotate the secrets.

---

**6. A company hosts an application in a private subnet. The company has already integrated the application with Amazon Cognto. The company uses an Amazon Cognto user pool to authenticate users. The company needs to modify the application so the application can securely store user documents in an Amazon S3 bucket. Which combination of steps will securely integrate Amazon S3 with the application?**
- A. Choose two. create an Amazon Cognto identity pool to generate secure Amazon S3 access tokens for users when they successfully log in. ✅
- B. Use the existing Amazon Cognto user pool to generate Amazon S3 access tokens
- C. Create an Amazon S3 VPC endpoint in the same VPC where the company hosts the application. ✅
- D. Create an NAT gateway in the VPC where the company hosts the application. Assign a policy to the S3 bucket to deny any request that is not initiated from Amazon Cognito.
- E. Attach a policy to the S3 bucket that allows access only from the user's IP addresses.

---

**7. A company has an automobile sales website that stores its listings in a database on Amazon RDS. When an automobile is sold, the listing needs to be removed from the website and the data must be sent to multiple target systems. Which design should a solutions architect recommend?**
- A. Create an AWS Lambda function triggered when the database on Amazon RDS is updated to send the information to an Amazon simple Q service, Amazon SQS Q for the targets to consume.
- B. Create an AWS Lambda function triggered when the database on Amazon RDS is updated to send the information to an Amazon simple Q service. Amazon SQS FIFOQ for the targets to consume.
- C. Subscribe to an RDS event notification and send an Amazon simple Q service. Amazon SQS Q fanned out to multiple Amazon simple notification service. Amazon SNS topics. Use AWS Lambda functions to update the targets.
- D. Subscribe to an RDS event notification and send an Amazon simple notification service. Amazon SNS topic fanned out to multiple Amazon simple Q service Amazon SQS Q's. Use AWS Lambda functions to update the targets. ✅

---

**8. A company has a small Python application that processes JSON documents and outputs the results to an on- premises SQL database. The application runs thousands of times each day. The company wants to move the application to the AWS cloud. The company needs a highly available solution that maximizes scalability and minimizes operational overhead. Which solution will meet these requirements?**
- A. Place the JSON documents in an Amazon S3 bucket. Run the Python code on multiple Amazon EC2 instances to process the documents. Store the results in an Amazon Aurora DB cluster.
- B. Place the JSON documents in an Amazon S3 bucket. Create an AWS Lambda function that runs the Python code to process the documents as they arrive in the S3 bucket. Store the results in an Amazon Aurora DB cluster. ✅
- C. Place the JSON documents in an Amazon Elastic Block Store Amazon EBS volume. Use the EBS multi-attach feature to attach the volume to multiple Amazon EC2 instances. Run the Python code on the EC2 instances to process the documents. Store the results on an Amazon RDSDB instance. Dplace the JSON documents in an Amazon simple Q service. Amazon SQS Q as messages. Deploy the Python code as a container on an Amazon Elastic Container Service Amazon ECS cluster that is configured with the Amazon EC2 launch type. Use the container to process the SQS messages. Store the results on an Amazon RDSDB instance.

---

**9. A company has an AWS glue extract, transform, and load ETL job that runs every day at the same time. The job processes XML data that is in an Amazon S3 bucket. New data is added to the S3 bucket every day. A solutions architect notices that AWS Glue is processing all the data during each run. What should the solutions architect do to prevent AWS Glue from reprocessing old data?**
- A. Edit the job to use job bookmarks. ✅
- B. Edit the job to delete data after the data is processed.
- C. Edit the job by setting the number of workers field to one.
- D. Use a fine matches machine learning ML transform.

---

**10. A company has created an image analysis application in which users can upload photos and add photo frames to their images. The users upload images and metadata to indicate which photo frames they want to add to their images. The application uses a single Amazon EC2 instance and Amazon DynamoDB to store the metadata. The application is becoming more popular and the number of users is increasing. The company expects the number of concurrent users to vary significantly depending on the time of day and day of week. The company must ensure that the application can scale to meet the needs of the growing user base. Which solution meets these requirements?**
- A. Use AWS Lambda to process the photos. Store the photos and metadata in DynamoDB.
- B. Use Amazon Kinesis data fire hose to process the photos and to store the photos and metadata.
- C. Use AWS Lambda to process the photos. Store the photos in Amazon S3. Retain Dynamo DB to store the metadata. ✅
- D. Increase the number of EC2 instances to three. Use provisioned IOPS SSD, IO2, Amazon Elastic Block Store, Amazon EBS volumes to store the photos and metadata.

---

**11. A solution's architect must design a solution that uses Amazon CloudFront with an Amazon S3 origin to store a static website. The company's security policy requires that all website traffic be inspected by AWS WAF. How should the solutions architect comply with these requirements?**
- A. Configure an S3 bucket policy to accept requests coming from the AWS WAF Amazon resource name ARN only.
- B. Configure Amazon CloudFront to forward all incoming requests to AWS WAF before requesting content from the S3 origin.
- C. Configure a security group that allows Amazon CloudFront IP addresses to access Amazon S3 only. Associate AWS WAF to CloudFront.
- D. Configure Amazon CloudFront and Amazon S3 to use an origin access identity OI to restrict access to the S3 bucket. enable AWS WAF on the distribution. ✅

---

**12. A company's image hosting website gives users around the world the ability to upload, view, and download images from their mobile devices. The company currently hosts the static website in an Amazon S3 bucket. Because of the website's growing popularity, the website's performance has decreased. Users have reported latency issues when they upload and download images. The company must improve the performance of the website. Which solution will meet these requirements with the least implementation effort?**
- A. Configure an Amazon CloudFront distribution for the S3 bucket to improve the download performance. Enable S3 transfer acceleration to improve the upload performance. ✅
- B. Configure Amazon EC2 instances of the right sizes in multiple AWS regions. Migrate the application to the EC2 instances. Use an application load balancer to distribute the website traffic equally among the EC2 instances. Configure AWS global accelerator to address global demand with low latency.
- C. Configure an Amazon CloudFront distribution that uses the S3 bucket as an origin to improve the download performance. Configure the application to use CloudFront to upload images to improve the upload performance. Create S3 buckets in multiple AWS regions. Configure replication rules for the buckets to replicate users data based on the user's location. Redirect downloads to the S3 bucket that is closest to each user's location.
- D. Configure AWS Global Accelerator for the S3 bucket to improve network performance. Create an endpoint for the application to use global accelerator instead of the S3 bucket.

---

**13. A global company is using Amazon API gateway to design REST APIs for its loyalty club users in the US East1 region and the AP Southeast 2 region. A solutions architect must design a solution to protect these API gateway managed REST APIs across multiple accounts from SQL injection and cross-sight scripting attacks. Which solution will meet these requirements with the least amount of administrative effort?**
- A. Set up AWS WAF in both regions. Associate regional web ACLs with an API stage.
- B. Set up AWS firewall manager in both regions. Centrally configure AWSW AAF rules. ✅
- C. Set up AWS Shield in Bath regions. Associate regional web ACL with an API stage.
- D. Set up AWS Shield in one of the regions. Associate regional web ACL with an API stage. Okay.

---

**14. A solutions architect is optimizing a website for an upcoming musical event. Videos of the performances will be streamed in real time and then will be available on demand. The event is expected to attract a global online audience. Which service will improve the performance of both the real time and on demand streaming?**
- A. Amazon CloudFront ✅
- B. AWS Global Accelerator.
- C. Amazon Route 53.
- D. Amazon S3 Transfer Acceleration.

---

**15. A solutions architect needs to help a company optimize the cost of running an application on AWS. The application will use Amazon EC2 instances, AWS Fargate, and AWS Lambda for compute within the architecture. The EC2 instances will run the data ingestion layer of the application. EC2 usage will be sporadic and unpredictable. Workloads that run on EC2 instances can be interrupted at any time. The application front end will run on Fargate and Lambda will serve the API layer. The front-end utilization and API layer utilization will be predictable over the course of the next year. Which combination of purchasing options will provide the most cost-effective solution for hosting this application? Choose two.**
- A. Use spot instances for the data ingestion layer. ✅
- B. Use on demand instances for the data ingestion layer.
- C. Purchase a one-year compute savings plan for the front end and API layer. ✅
- D. Purchase one-year all upfront reserved
- E. Purchase a one-year EC2 instance savings plan for the front end and API layer.

---

**16. A company has a data ingestion workflow that includes the following components. An Amazon simple notification service, Amazon SNS topic that receives notifications about new data deliveries. An AWS Lambda function that processes and stores the data. The ingestion workflow occasionally fails because of network connectivity issues. When failure occurs, the corresponding data is not ingested unless the company manually reruns the job. What should a solutions architect do to ensure that all notifications are eventually processed?**
- A. Configure the Lambda function for deployment across multiple availability zones.
- B. Modify the Lambda functions configuration to increase the CPU and memory allocations for the function.
- C. Configure the SNS topics retry strategy to increase both the number of retries and the wait time between retries.
- D. Configure an Amazon simple Q service Amazon SQS Q as the onfailure destination. Modify the Lambda function to process messages in the queue. ✅

---

**17. A company runs multiple workloads on virtual machines VMs in an on premises data center. The company is expanding rapidly. The on- premises data center is not able to scale fast enough to meet business needs. The company wants to migrate the workloads to AWS. The migration is time-sensitive. The company wants to use a lift and shift strategy for non-critical workloads. Which requirements? Choose three..**
- A. Use the AWS schema conversion tool AWSC SCT to collect data about the VMs.
- B. Use AWS application migration service. Install the AWS replication agent on the VMs. ✅
- C. Complete the initial replication of the VMs. Launch test instances to perform acceptance tests on the VMs. ✅
- D. Stop all operations on the VMs. Launch a cut over instance. ✅
- E. Use AWS app 2 container A2C to collect data about the VMs. F. Use AWS database migration service AWSDMS to migrate the VMs.

---

**18. A security team wants to limit access to specific services or actions in all of the teams AWS accounts. All accounts belong to a large organization in AWS organizations. The solution must be scalable and there must be a single point where permissions can be maintained. What should a solutions architect do to accomplish this?**
- A. A create an ACL to provide access to the services or actions.
- B. Create a security group to allow accounts and attach it to user groups.
- C. Create cross account roles in each account to deny access to the services or actions.
- D. Create a service control policy in the root organizational unit to deny access to the services or actions. ✅

---

**19. A company needs to retain application log files for a critical application for 10 years. The application team regularly accesses logs from the past month for troubleshooting, but logs older than 1 month are rarely accessed. The application generates more than 10 terab of logs per month. Which storage option meets these requirements most cost-effectively?**
- A. Store the logs in Amazon S3. Use AWS backup to move logs more than 1 month old to S3 Glacier deep archive.
- B. Store the logs in Amazon S3. Use S3 life cycle policies to move logs more than 1 month old to S3 Glacier Deep Archive. ✅
- C. Store the logs in Amazon CloudWatch logs. Use AWS backup to move logs more than one month old to S3 Glacier deep archive.
- D. Store the logs in Amazon CloudWatch logs. Use Amazon S3 life cycle policies to move logs more than 1 month old to S3 Glacier deep archive.

---

**20. A medical records company is hosting an application on Amazon EC2 instances. The application processes customer data files that are stored on Amazon S3. The EC2 instances are hosted in public subnets. The EC2 instances access Amazon S3 over the internet, but they do not require any other network access. A new requirement mandates that the network traffic for file transfers take a private route and not be sent over the internet. Which change to the network architecture should a solutions architect recommend to meet this requirement?**
- A. Create a NAT gateway. Configure the route table for the public subnets to send traffic to Amazon S3 through the NAT gateway.
- B. Configure the security group for the EC2 instances to restrict outbound traffic so that only traffic to the S3 prefix list is permitted.
- C. Move the EC2 instances to private subnets. Create a VPC endpoint for Amazon S3 and link the endpoint to the route table for the private subnets. ✅
- D. Remove the internet gateway from the VPC. set up an AWS direct connect connection and route traffic to Amazon S3 over the direct connect connection.

---

**21. A company is concerned about the security of its public web application due to recent web attacks. The application uses an application load balancer ALB. A solutions architect must reduce the risk of DDOS attacks against the application. What should the solutions architect do to meet this requirement?**
- A. Add an Amazon inspector agent to the ALB.
- B. Configure Amazon Macy to prevent attacks.
- C. Enable AWS Shield Advance to prevent attacks. ✅
- D. Configure Amazon Guard Duty to monitor the ALB.

---

**22. A company runs its e-commerce application on AWS. Every new order is published as a massage in a Rabbit MQ that runs on an Amazon EC2 instance in a single availability zone. These messages are processed by a different application that runs on a separate EC2 instance. This application stores the details in a Postgrql database on another EC2 instance. All the EC2 instances are in the same availability zone. The company needs to redesign its architecture to provide the highest availability with the least operational overhead. What should a solutions architect do to meet these requirements?**
- A. Migrate the queue to a redundant pair active/standby of Rabbit MQ instances on Amazon MQ. Create a multi-AZ autoscaling group for EC2 instances that host the application. Create another multi-AZ autoscaling group for EC2 instances that host the PostgreSQL database.
- B. Migrate the queue to a redundant pair active/standby Migrate the database to run on a multi-AZ deployment of Amazon RDS for PostgreSQL. ✅
- C. Create a multi-AZ autoscaling group for EC2 instances that host the Rabbit MQ. Create another multi-AZ autoscaling group for EC2 instances that host the application. PostgreSQL.
- D. Create a multi-AZ Create a third multi-AZ autoscaling Postgregql database.

---

**23. A company collects data for temperature, humidity, and atmospheric pressure in cities across multiple continents. The average volume of data that the company collects from each site daily is 500 GB. Each site has a high-speed internet connection. The company wants to aggregate the data from all these global sites as quickly as possible in a single Amazon S3 bucket. The solution must minimize operational complexity. Which solution meets these requirements?**
- A. Eight. Turn on S3 transfer acceleration on the destination S3 bucket. Use multi-art uploads to directly upload site data to the destination S3 bucket. ✅
- B. Upload the data from each site to an S3 bucket in the closest region. Use S3 cross region replication to copy objects to the destination S3 bucket. Then remove the data from the origin S3 bucket.
- C. Schedule AWS Snowball Edge Storage Optimize device jobs daily to transfer data from each site to the closest region. Use S3 cross region replication to copy objects to the destination S3 bucket.
- D. Upload the data from each site to an Amazon EC2 instance in the closest region. Store the data in an Amazon Elastic Block Store Amazon EBS volume at regular intervals. Take an EBS snapshot and copy it to the region that contains the destination S3 bucket. Restore the EBS volume in that region.

---

**24. A company is running a multi-tier web application on premises. The web application is containerized and runs on a number of Linux hosts connected to a PostgreSQL database that contains user records. The operational overhead of maintaining the infrastructure and capacity planning is limiting the company's growth. A solutions architect must improve the application's infrastructure. Which combination of actions should the solutions architect take to accomplish this?**
- A. Choose two. migrate the PostgreSQL database to Amazon Aurora. B migrate the web application to be hosted on Amazon EC2 instances. ✅
- C. Set up an Amazon CloudFront distribution for the web application content.
- D. Set up Amazon Elastic between the web application and the PostgreSQL database.
- E. Migrate the web application to be hosted on AWS Fargate with Amazon Elastic Container Service Amazon ECS.

---

**25. A company is preparing to store confidential data in Amazon S3. For compliance reasons, the data must be encrypted at rest. Encryption key usage must be logged for auditing purposes. Keys must be rotated every year. Which solution meets these requirements and is the most operationally efficient?**
- A. Serverside encryption with customerp provided keys SSEC.
- B. Serverside encryption with Amazon S3 managed keys. S SES S3.
- C. Serverside encryption with AWS KMS keys. S SSKMS with manual rotation.
- D. Serverside encryption with AWS KMS keys, S SKMS with automatic rotation. ✅

---

**26. A company is migrating its on- premises PostgreSQL database to Amazon Aurora PostgreSQL. The on- premises database must remain online and accessible during the migration. The Aurora database must remain synchronized with the on- premises database. Which combination of actions must a solutions architect take to meet these requirements?**
- A. Choose two. A create an ongoing replication task. B create C create a database backup of the on- premises database. C create an AWS database migration service AWSDMS replication server. ✅
- D. Convert the database schema by using the AWS schema conversion tool AWS SCT. E create an Amazon event bridge Amazon CloudWatch events rule to monitor the database synchronization.

---

**27. A company runs a stateless web application in production on a group of Amazon EC2 on demand instances behind an application load balancer. The application experiences heavy usage during an 8-hour period each business day. Application usage is moderate and steady overnight. Application usage is low during weekends. The company wants to minimize its EC2 costs without affecting the availability of the application. Which solution will meet these requirements?**
- A. Use spot instances for the entire workload.
- B. Use reserved instances for the baseline level of usage. Use spot instances for any additional capacity that the application needs. ✅
- C. Use on demand instances for the baseline level of usage. Use spot instances for any additional capacity that the application needs.
- D. Use dedicated instances for the baseline level of usage. Use ondemand instances for any additional capacity that the application needs.

---

**28. A company is running an online transaction processing OLTP workload on AWS. This workload uses an unencrypted Amazon RDSDB instance in a multi-AZ deployment. Daily database snapshots are taken from this instance. What should a solutions architect do to ensure the database and snapshots are always encrypted moving forward?**
- A. Encrypt a copy of the latest DB snapshot. Replace existing DB instance by restoring the encrypted snapshot. ✅
- B. Create a new encrypted Amazon Elastic Block Store Amazon EBS volume and copy the snapshots to it. Enable encryption on the DB instance.
- C. Copy the snapshots and enable encryption using AWS key management service. AWSKMS. Restore encrypted snapshot to an existing DB instance. Decopy the snapshots to an Amazon S3 bucket that is encrypted using serverside encryption with AWS key management service. AWSKMS managed keys s okay

---

**29. A company sells ringtones created from clips of popular songs. The files containing the ringtones are stored in Amazon S3 standard and are at least 128 kilob in size. The company has millions of files, but downloads are infrequent for ringtones older than 90 days. The company needs to save money on storage while keeping the most accessed files readily available for its users. Which action should the company take to meet these requirements most cost-effectively?**
- A. Configure S3 standard and frequent access S3 standard IIA storage for the initial storage tier of the objects.
- B. Move the files to S3 intelligent tiering and configure it to move objects to a less expensive storage tier after 90 days.
- C. Configure S3 inventory to manage objects and move them to S3 standard and frequent access. S3 standard 1A after 90 days.
- D. Implement an S3 life cycle policy that moves the objects from S3 standard to S3 standard and frequent access S3 standard 1A after 90 days. ✅

---

**30. A company has a highly dynamic batch processing job that uses many Amazon EC2 instances to complete it. The job is stateless in nature, can be started and stopped at any given time with no negative impact, and typically takes upwards of 60 minutes total to complete. The company has asked a solutions architect to design a scalable and cost-effective solution that meets the requirements of the job. What should the solutions architect recommend?**
- A. Implement EC2 spot instances. ✅
- B. Purchase EC2 reserved instances.
- C. Implement EC2 on demand instances.
- D. Implement the processing on AWS Lambda.

---

**31. An application runs on Amazon EC2 instances across multiple availability zonas. The instances run in an Amazon EC2 autoscaling group behind an application load balancer. The application performs best when the CPU utilization of the EC2 instances is at or near 40%. What should a solutions architect do to maintain the desired performance across all instances in the group?**
- A. Use a simple scaling policy to dynamically scale the autoscaling group.
- B. Use a target tracking policy to dynamically scale the autoscaling group. ✅
- C. Use an AWS Lambda function to update the desired autoscaling group capacity.
- D. Use scheduled scaling actions to scale up and scale down the autoscaling group.

---

**32. A global company hosts its web application on Amazon EC2 instances behind an application load balancer, ALB. The web application has static data and dynamic data. The company stores its static data in an Amazon S3 bucket. The company wants to improve performance and reduce latency for the static data and dynamic data. The company is using its own domain name registered with Amazon Route 53. What should a solutions architect do to meet these requirements?**
- A. Create an Amazon CloudFront distribution that has the S3 bucket and the ALB as origins. Configure Route 53 to route traffic to the CloudFront distribution. ✅
- B. Create an Amazon CloudFront distribution that has the ALB as an origin. Create an AWS global accelerator standard accelerator that has the S3 bucket as an endpoint. Configure route 53 to route traffic to the CloudFront distribution.
- C. Create has the S3 bucket as an origin. Create an AWS Global Accelerator Standard Accelerator that has the ALB and the CloudFront distribution as endpoints. Create a custom domain name that points to the accelerator DNS name. Use the custom domain name as an endpoint for the web application.
- D. Create an Amazon CloudFront distribution that has the ALB as an origin. Create an AWS Global Accelerator Standard Accelerator that has the S3 bucket as an endpoint. Create two domain names. Point one domain name to the CloudFront DNS name for dynamic content. Point the other domain name to the accelerator DNS name for static content. Use the domain names as endpoints for the web application.

---

**33. A company's containerized application runs on an Amazon EC2 instance. The application needs to download security certificates before it can communicate with other business applications. The company wants a highly secure solution to encrypt and decrypt the certificates in near real time. The solution also needs to store data in highly available storage after the data is encrypted. Which solution will meet these requirements with the least operational overhead?**
- A. Create AWS secrets manager secrets for encrypted certificates. Manually update the certificates as needed. Control access to the data by using fine grained IM access.
- B. Create an AWS Lambda function that uses the Python cryptography library to receive and perform encryption operations. store the function in an Amazon S3 bucket.
- C. Create an AWS key management service. AWS KMS customer managed key. Allow the EC2 role to use the KMS key for encryption operations. Store the encrypted data on Amazon S3. ✅
- D. Create an AWS key management service. AWS KMS customer managed key. Allow the EC2 role to use the KMS key for encryption operations. Store the encrypted data on Amazon elastic block store Amazon EBS volumes.

---

**34. A company recently migrated a message processing system to AWS. The system receives messages into an active MQ running on an Amazon EC2 instance. Messages are processed by a consumer application running on Amazon EC2. The consumer application processes the messages and writes results to a MySQL database running on Amazon EC2. The company wants this application to be highly available with low operational complexity. Which architecture offers the highest availability?**
- A. Add a second active MQ server to another availability zone. Add an additional consumer EC2 instance in another availability zone. Replicate the MySQL database to another availability zone.
- B. Use Amazon MQ with active/standby brokers configured across two availability zones. Add an additional consumer EC2 instance in zone.
- C. Use Amazon MQ with another availability zone. Use Amazon RDS for MySQL with multi-AZ enabled.
- D. Use Amazon MQ with active/standby brokers configured across two availability zones. Add an autoscaling group for the consumer EC2 instances across two availability zones. Use Amazon RDS for MySQL with multi-AZ enabled. ✅

---

**35. A company hosts a website analytics application on a single Amazon EC2 on demand instance. The analytics software is written in PHP and uses a MySQL database. The analytics software, the web server that provides PHP and the database server are all hosted on the EC2 instance. The application is showing signs of performance degradation during busy times and is presenting 5xx errors. The company needs to make the application scale seamlessly. Which solution will meet these requirements most cost effectively?**
- A. Migrate the database to an Amazon RDS for MySQL DB instance. Create an AMI of the web application. Use the AMI to launch a second EC2 on demand instance. Use an application load balancer to distribute the load to each EC2 instance.
- B. Migrate the database to demand instance. Use Amazon Route 53 weighted routing to distribute the load across the two EC2 instances.
- C. Migrate the database to an Amazon Aurora MySQLDB instance. Create an AWS Lambda function to stop the EC2 instance and change the instance type. Create an Amazon CloudWatch alarm to invoke the Lambda function when CPU utilization surpasses 75%.
- D. Migrate the database to an Amazon Aurora MySQL DB instance. Apply the AMI to a launch template. Create an autoscaling group with the launch template. Configure the launch template to use a spot fleet. Attach an application load balancer to the autoscaling group. ✅

---

**36. A company wants to build a scalable key management infrastructure to support developers who need to encrypt data in their applications. What should a solutions architect do to reduce the operational burden?**
- A. Use multiffactor authentication MFA to protect the encryption keys.
- B. Use AWS key management service AWSKMS to protect the encryption keys. ✅
- C. Use AWS certificate manager ACM to create, store and assign the encryption keys.
- D. Use an IM policy to limit the scope of users who have access permissions to protect the encryption keys.

---

**37. A company hosts a data lake on AWS. The data lake consists of data in Amazon S3 and Amazon RDS for PostgreSQL. The company needs a reporting solution that provides data visualization and includes all the data sources within the data lake. Only the company's management team should have full access to all the visualizations. The rest of the company should have only limited access. Which solution will meet these requirements?**
- A. Create an analysis in Amazon Quicksite. Connect all the data sources and create new data sets. Publish dashboards to visualize the data. Share the dashboards with the appropriate IM roles.
- B. Create an analysis in Amazon Quicksite. Connect all the data sources and create new data sets. Publish dashboards to visualize the data. Share the dashboards with the appropriate users and groups. ✅
- C. Create an AWS Glue table and crawler for the data in Amazon S3. Create an AWS Glue extract. Transform and load ETL job to produce reports. Publish the reports to Amazon S3. Use S3 bucket policies to limit access to the reports.
- D. Create an AWS glue table and crawler for the data in Amazon S3. Use Amazon Athena federated query to access data within Amazon RDS for PostgreSQL. Generate reports by using Amazon Athena. Publish the reports to Amazon S3. Use S3 bucket policies to limit access to the reports.

---

**38. A company runs its media rendering application on premises. The company wants to reduce storage costs and has moved all data to Amazon S3. The on- premises rendering application needs low latency access to storage. The company needs to design a storage solution for the application. The storage solution must maintain the desired application performance. Which storage solution will meet these requirements in the most cost effective way?**
- A. A use mount point for Amazon S3 to access the data in Amazon S3 for the on- premises application.
- B. Configure an Amazon S3 file gateway to provide storage for the on- premises application. ✅
- C. Copy the data from Amazon S3 to Amazon FSX for Windows file server. Configure an Amazon FSX file gateway to provide storage for the on- premises application.
- D. Configure an on- premises file server. Use the Amazon S3 API to connect to S3 storage. Configure the application to access the storage from the on- premises file server.

---

**39. A digital image processing company wants to migrate its on- premises monolithic application to the AWS cloud. The company processes thousands of images and generates large files as part of the processing workflow. The company needs a solution to manage the growing number of image processing jobs. The solution must also reduce the manual tasks in the image processing workflow. The company does not want to manage the underlying infrastructure of the solution. Which solution will meet these requirements with the least operational overhead?**
- A. A use Amazon elastic container service Amazon ECS with Amazon EC2 spot instances to process the images. Configure Amazon simple Q service, Amazon SQS to orchestrate the workflow. Store the processed files in Amazon Elastic File System, Amazon EFS
- B. Use AWS batch jobs to process the images. Use AWS Step Functions to orchestrate the workflow. Store the process files in an Amazon S3 bucket. ✅
- C. Use AWS Lambda functions and Amazon EC2 spot instances to process the images. Store the processed files in Amazon FSX.
- D. Deploy a group of Amazon EC2 instances to process the images. Use AWS Step Functions to orchestrate the workflow. Store the process files in an Amazon Elastic Block Store. Amazon EBS volume.

---

**40. A company recently migrated to AWS and wants to implement a solution to protect the traffic that flows in and out of the production VPC. The company had an inspection server in its on premises data center. The inspection server performed specific operations such as traffic flow inspection and traffic filtering. The company wants to have the same functionalities in the AWS cloud. Which solution will meet these requirements?**
- A. Use Amazon Guard Duty for traffic inspection and traffic filtering in the production VPC.
- B. Use traffic mirroring to mirror traffic from the production VPC for traffic inspection and filtering.
- C. Use AWS network firewall to create the required rules for traffic inspection and traffic filtering for the production VPC. ✅
- D. Use AWS firewall manager to create the required rules for traffic inspection and traffic filtering for the production VPC.

---

**41. A company is building a containerized application on premises and decides to move the application to AWS. The application will have thousands of users soon after it is deployed. The company is unsure how to manage the deployment of containers at scale. The company needs to deploy the containerized application in a highly available architecture that minimizes operational overhead. Which solution will meet these requirements?**
- A. Store container images in an Amazon elastic container registry, Amazon ECR repository. Use an Amazon Elastic Container Service, Amazon ECS cluster with the AWS Fargate launch type to run the containers. Use target tracking to scale automatically based on demand. ✅
- B. Elastic Container Registry, Amazon ECR with the Amazon EC2 launch type to run scale automatically based on demand.
- C. Store container images in a repository that runs on an Amazon EC2 instance. Run the containers on EC2 instances that are spread across multiple availability zones. Monitor the average CPU utilization in Amazon CloudWatch. Launch new EC2 instances as needed.
- D. Create an Amazon EC2 Amazon machine image AMI that contains the container image. Launch EC2 instances in an autoscaling group across multiple availability zones. Use an Amazon CloudWatch alarm to scale out EC2 instances when the average CPU utilization threshold is breached.

---

**42. A company has a three- tier web application that processes orders from customers. The web tier consists of processing tier consists of EC2 instances. The company decoupled the web tier and processing tier by using Amazon simple Q service Amazon SQS. The storage layer uses Amazon Dynamo DB. At peak times, some users report processing delays and hauls. The company has noticed that during these delays, the EC2 instances are running at 100% CPU usage and the SQSQ fills up. The peak times are variable and unpredictable. The company needs to improve the performance of the application. Which**
- A. Use scheduled scaling for Amazon EC2 autoscaling to scale out the processing tier instances for the duration of peak usage times. Use the CPU utilization metric to determine when to scale.
- B. Use Amazon Elastic for Reddus in front of the DynamoDB backend tier. Use target utilization as a metric to determine when to scale.
- C. Add an Amazon CloudFront distribution to cache the responses for the web tier. Use HTTP latency as a metric to determine when to scale.
- D. Use an Amazon EC2 autoscaling target tracking policy to scale out the processing tier instances. Use the approximate number of messages attribute to determine when to scale. ✅

---

**43. A company wants to migrate its on premises data center to AWS. According to the company's compliance requirements, the company can use only the AP northeast 3 region. Company administrators are not permitted to connect VPCs to the internet. Which solutions will meet these requirements?**
- A. Choose two. Use AWS control tower to implement data residency guardrails to deny internet access and deny access to all AWS regions except AP Northeast 3. ✅
- B. Use rules in AWS WAF to prevent internet access. Deny access to all AWS regions except AP Northeast 3 in the AWS account settings.
- C. Use AWS organizations to configure service control policies SCPs that prevent VPCs from gaining internet except AP Northeast 3. ✅
- D. Create an outbound rule for the network ACL in each VPC to deny all traffic from 0.0.0.0/ 0/0. Create an IM policy for each user to prevent the use of any AWS region other than AP Northeast 3.
- E. Use AWS config to activate managed rules to detect and alert for internet gateways and to detect and alert for new resources deployed outside of AP Northeast 3.

---

**44. A gaming company is designing a highly available architecture. The application runs on a modified Linux kernel and supports only UDPbased traffic. The company needs the front-end tier to provide the best possible user experience. That tier must have low latency, route traffic to the nearest edge location and provide static IP addresses for entry into the application endpoints. What should a solutions architect do to meet these requirements?**
- A. Configure Amazon Route 53 to forward requests to an application load balancer. Use AWS Lambda for the autoscaling. This is an incorrect solution. First, an application load balancer ALB operates at layer 7 HTTP/S and does not support UDP traffic. Second, Amazon Route 53's DNS routing is not as performant for real-time applications as a service that uses a global network. Third, using AWS Lambda is not suitable for an application that runs on a modified Linux kernel. B, configure Amazon CloudFront to forward requests to a network load balancer. Use AWS Lambda for the application in an AWS application autoscaling group. This is an incorrect solution. Amazon CloudFront is primarily a content delivery network CDN for caching web content HTTP/S and is not designed to handle non-HTTP UDP traffic. While it has some support for dynamic content, it is not the right tool for a gaming application that exclusively uses UDP.
- B. Configure Amazon CloudFront to forward requests to a network load balancer. Use AWS Lambda for the application in an AWS application autoscaling group.
- C. Configure AWS Global Accelerator to forward requests to a network load balancer. Use Amazon EC2 instances for the application in an EC2 autoscaling group. ✅
- D. Configure Amazon API gateway to forward requests to an application load balancer. use Amazon EC2 instances for the application in an EC2 autoscaling group. This is an incorrect solution. Amazon API gateway is designed for restful APIs and operates at layer 7 HTTP/S. So, it does not support UDP traffic. Like the ALB, this is the wrong service for the applications protocol. This brings us to option C, which is the correct solution. Perfectly matches all the requirements of the question. AWS Global Accelerator is a service that uses the AWS Global network to route traffic to the nearest edge location, improving performance and providing static IP addresses. It operates at layer 4 and is specifically designed for non-HTTP use cases like gaming that use TCP or UDP protocols. The traffic is then forwarded to a network load balancer, NLB, which also operates at layer 4 and is the only elastic load balancer that natively supports UDP traffic. Finally, the NLB routes traffic to Amazon EC2 instances in an autoscaling group. This combination provides the high availability, low latency, UDP support, and static IP addresses required for the application. group.

---

**45. A company runs its two-tier e-commerce website on AWS. The web tier consists of a load balancer that sends traffic to Amazon EC2 instances. The database tier uses an Amazon RDSDB instance. The EC2 instances and the RDSDB instance should not be exposed to the public internet. The EC2 instances require internet access to complete payment processing of orders through a third party web service. The application must be highly available. Which combination of configuration options will meet these requirements?**
- A. Choose two. a use an autoscaling group to launch the EC2 instances in private subnets. Deploy an RDS multi-AZDB instance in private subnets. ✅
- B. Configure a VPC with two private subnets and two NAT gateways across two availability zones. Deploy an application load balancer in the private subnets.
- C. Use an autoscaling group to launch the EC2 instances in public subnets across two availability zones. Deploy an RDS multi-AZDB instance in private subnets.
- D. Configure a VPC with one public subnet, one private subnet, application load balancer in the public subnet.
- E. Configure a VPC with two public subnets, two private subnets, and two NAT gateways across two availability zones. Deploy an application load balancer in the public subnets. ✅

---

**46. A company hosts its enterprise resource planning ERP system in the US East1 region. The system runs on Amazon EC2 instances. Customers use a public API that is hosted on the EC2 instances to exchange information with the ERP system. International customers report slow API response times from their data centers. Which solution will improve response times for the international customers most cost-effectively?**
- A. Create an AWS direct connect connection that has a public virtual interface VIF to provide connectivity from each customer's data center to US East one. Route customer API requests by using a direct connect gateway to the ERP system API.
- B. Set up an Amazon CloudFront distribution in front of the API. Configure the caching optimized managed cache policy to provide improved cache efficiency.
- C. Set up AWS Global Accelerator. Configure listeners for the necessary ports. Configure endpoint groups for the appropriate regions to distribute traffic. Create an endpoint in the group for the API. ✅
- D. Use AWS sightto-sightVPN to establish dedicated VPN tunnels between regions and customer networks. Route traffic to the API over the VPN connections.

---

**47. A company runs workloads on AWS. The company needs to connect to a service from an external provider. The service is hosted in the provider's VPC. According to the company's security team, the connectivity must be private and must be restricted to the target service. The connection must be initiated only from the company's VPC. Which solution will mass these requirements?**
- A. Create a VPC peering connection between the company's VPC and the provider's VPC. Update the route table to connect to the target service.
- B. Ask the provider to create a virtual private gateway in its VPC. Use AWS private link to connect to the target service.
- C. Create a NAT gateway in a public subnet of the company's VP update the route table to connect to the target service.
- D. Ask the provider to create a VPC endpoint for the target service. Use AWS private link to connect to the target service. ✅

---

**48. A company wants to use high performance computing HPC infrastructure on AWS for financial risk modeling. The company's HPC workloads run on Linux. Each HPC workflow runs on hundreds of Amazon EC2 spot instances is short-lived and generates thousands of output files that are ultimately stored in persistent storage for analytics and long-term future use. The company seeks a cloud storage solution that permits the copying of on- premises data to long-term persistent storage to make data available for processing by all EC2 instances. The solution should also be a high performance file system that is integrated with persistent storage to read and write data sets and output files. Which combination of AWS services meets these requirements?**
- A. Amazon FSX for Luster integrated with Amazon S3. ✅
- B. Amazon FSX for Windows File Server integrated with Amazon S3.
- C. Amazon S3 Glacier integrated with Amazon Elastic Block Store. Amazon EBS.
- D. Amazon S3 bucket with a VPC endpoint integrated with an Amazon Elastic Block Store. Amazon EBS generalpurpose SSD GP2 volume.

---

**49. A company recently started using Amazon Aurora as the data store for its global e-commerce application. When large reports are run, developers report that the e-commerce application is performing poorly. After reviewing metrics in Amazon CloudWatch, a solutions architect finds that the reads and CPU utilization metrics are spiking when monthly reports run. What is the most cost-effective solution?**
- A. Migrate the monthly reporting to Amazon Redshift.
- B. Migrate the monthly reporting to an Aurora replica. ✅
- C. Migrate the Aurora database to a larger instance class.
- D. Increase the provisioned IOPS on the Aurora instance.

---

**50. A large media company hosts a web application on AWS. The company wants to start caching confidential media files so that users around the world will have reliable access to the files. The content is stored in Amazon S3 buckets. The company must deliver the content quickly regardless of where the requests originate geographically. Which solution will meet these requirements?**
- A. Use AWS data sync to connect the S3 buckets to the web application.
- B. Deploy AWS Global Accelerator to connect the S3 buckets to the web application.
- C. Deploy Amazon CloudFront to connect the S3 buckets to CloudFront edge servers. ✅
- D. Use Amazon Simple Q service Amazon SQS to connect the S3 buckets to the web application.

---

**51. A company wants to migrate its existing on premises monolithic application to AWS. The company wants to keep as much of the front-end code and the backend code as possible. However, the company wants to break the application into smaller applications. A different team will manage each application. The company needs a highly scalable solution that minimizes operational overhead. Which solution will meet these requirements?**
- A. Host the application on AWS Lambda. Integrate the application with Amazon API gateway.
- B. Host the application with AWS Amplify. Connect the application to an Amazon API gateway API that is integrated with AWS Lambda.
- C. Host the application on Amazon EC2 instances. Set up an application load balancer with EC2 instances in an autoscaling group as targets.
- D. Host the application on Amazon Elastic Container Service. Amazon ECS. Set up an application load balancer with Amazon ECS as the target. ✅

---

**52. A company is preparing to deploy a new serverless workload. A solutions architect must use the principle of least privilege to configure permissions that will be used to run an AWS Lambda function. An Amazon event bridge Amazon CloudWatch events rule will invoke the function. Which solution meets these requirements. Add an execution role to the function with lambda.**
- A. Invoke function as the action and asterisk as the principle.
- B. action and service. Lambda.mazonabws.com as the principle.
- C. Add a resource-based policy to the function with lambda asterisk as the action and service. Events.mazonawws.com as the principle.
- D. Add a action and service. Events.mamazonws.com as the principle. ✅

---

**53. A company uses AWS systems manager for routine management and patching of Amazon EC2 instances. The EC2 instances are in an IP address type target group behind an application load balancer ALB. New security protocols require the company to remove EC2 instances from service during a patch. When the company attempts to follow the security protocol during the next patch, the company receives errors during the patching window. Which combination of solutions will resolve the errors? Choose two.**
- A. Change the target type of the target group from IP address type to instance type.
- B. Continue to use the existing systems manager document without changes because it is already optimized to handle instances that are in an IP address type target group behind an ALB.
- C. Implement the OC 2 patch load balancer instance systems manager automation document to manage the patching process. ✅
- D. Use systems manager maintenance windows to automatically remove the instances from service to patch the instances. ✅
- E. Configure systems manager state manager to remove the instances from service and manage the patching schedule. Use ALB health checks to reroute traffic.

---

**54. A company has implemented a self-managed DNS solution on three Amazon EC2 instances behind a network load balancer NLB in the US West 2 region. Most of the company's users are located in the United States and Europe. The company wants to improve the performance and availability of the solution. The company launches and configures three EC2 instances in the EU West1 region and adds the EC2 instances as targets for a new NLB. Which solution can the company use to route traffic to all the EC2 instances?**
- A. Create an Amazon Route 53 geoloccation routing policy to route requests to one of the two NLBs. Create an Amazon CloudFront distribution. Use the Route 53 record as the distribution's origin.
- B. Create a standard accelerator in AWS Global Accelerator. Create endpoint groups in US West 2 and EU West one. Add the two NLBs as endpoints for the endpoint groups. ✅
- C. Attach Elastic IP addresses to the six EC2 instances. Create an policy to route requests to one of the 6 EC2 instances. Create an Amazon CloudFront distribution. Use the route 53 record as the distribution's origin.
- D. Replace the two NLBs with two application load balancers. ALBs. Create an Amazon Route 53 latency routing two ALBs. Create an Amazon CloudFront the distribution's origin.

---

**55. A company runs a production application on a fleet of Amazon EC2 instances. The application reads the data from an Amazon SQSQ and processes the messages in parallel. The message volume is unpredictable and often has intermittent traffic. This application should continually process messages without any downtime. Which solution meets these requirements most cost effectively.**
- A. Use spot instances exclusively to handle the maximum capacity required.
- B. Use reserved instances exclusively to handle the maximum capacity required.
- C. Use reserved instances for the baseline capacity and use spot instances to handle additional capacity. ✅
- D. Use reserved instances for the baseline capacity and use on demand instances to handle additional capacity.

---

**56. A company is migrating an application from on premises servers to Amazon EC2 instances. As part of the migration design requirements, a solutions architect must implement infrastructure metric alarms. The company does not need to take action if CPU utilization increases to more than 50% for a short burst of time. However, if the CPU utilization increases to more than 50% and redo on the disk are high at the same time, the company needs to act as soon as possible. The solutions architect also must reduce false alarms. What should the solutions architect do to meet these requirements?**
- A. Create Amazon CloudWatch composite alarms where possible. ✅
- B. Create Amazon CloudWatch dashboards to visualize the metrics and react to issues quickly.
- C. Create Amazon CloudWatch synthetics canaries to monitor the application and raise an alarm.
- D. Create single Amazon CloudWatch metric alarms with multiple metric thresholds where possible.

---

**57. A solutions architect must design a highly available infrastructure for a website. The website is powered by Windows web servers that run on Amazon EC2 instances. The solution's architect must implement a solution that can mitigate a large-scale DOS attack that originates from thousands of IP addresses. Downtime is not acceptable for the website. Which actions should the solutions architect take to protect the website from such an attack? Choose two.**
- A. Use AWS Shield Advance to stop the DOS attack. B configure Amazon Guard Duty to automatically block the attackers. ✅
- C. Configure the website to use Amazon CloudFront for both static and dynamic content.
- D. Use an AWS Lambda function to automatically add attacker IP addresses to VPC network ACL.
- E. Use EC2 spot instances in an autoscaling group with a target tracking scaling policy that is set to 80% CPU utilization.

---

**58. A media company is evaluating the possibility of moving its systems to the AWS cloud. The company needs at least 10 tab of storage with the maximum possible IO performance for video processing, 300 TB of very durable storage for storing media content, and 900 TB of storage to meet requirements for archival media that is not in use anymore. Which set of services should a solutions architect recommend to meet these requirements?**
- A. Amazon EBS for maximum performance. Amazon S3 for durable data storage and Amazon S3 Glacier for archival storage.
- B. Amazon EBS for maximum performance, Amazon EFS for option is incorrect. As mentioned above, EBS is not the best for maximum IO performance. Additionally, Amazon EFS is a file system service that is not as durable or cost-effective for a massive amount of general media content compared to Amazon S3. S3 is designed for object storage with very high durability.
- C. Amazon EC2 instance store for maximum storage, and Amazon S3 for archival storage. This option is incorrect. It correctly identifies Amazon EC2 instance store for maximum performance. But it incorrectly suggests Amazon EFS for durable data storage. Amazon S3 is the industry standard for highly durable object storage. It also incorrectly recommends Amazon S3 for archival storage as S3 Glacier is a purpose-built much more cost-effective service for long-term archiving. This brings us to option D which is the correct solution. It perfectly maps each requirement to the most suitable AWS service. For the maximum possible IO performance required for video processing, Amazon EC2 instance store is the best choice. It is physically attached providing extremely low latency and high IOPS. For the 300 TB of very durable storage for media content, Amazon S3 is the ideal service. S3 is designed for 99.999999999% durability and is a scalable cost-effective solution for storing massive amounts of data. Finally, for the 900 TB of storage to meet requirements for archival media, Amazon S3 Glacier is the best choice. It is a very lowcost archival storage class designed for data that is not in active use and can be retrieved with flexible timelines. Therefore, the correct solution is
- D. Amazon EC2 Instant Store for maximum performance. Amazon S3 for durable data storage and Amazon S3 Glacier for archival storage. ✅

---

**59. A company has two applications. A sender application that sends messages with payloads to be processed and a processing application intended to receive the messages with payloads. The company wants to implement an AWS service to handle messages between the two applications. The sender application can send about 1,000 messages each hour. The messages may take up to 2 days to be processed. If the messages fail to process, they must be retained so that they do not impact the processing of any remaining messages. Which solution meets these requirements and is the most operationally efficient?**
- A. Set up an Amazon EC2 instance running a Reddus database. Configure both applications to use the instance. store, process, and delete the messages, respectively.
- B. Use an Amazon Kinesis data stream to receive the messages from the sender application. Integrate the processing application with the Kinesis client library, KCL
- C. Integrate the sender and processor applications with an Amazon simple Q service, Amazon SQSQ. Configure a dead letter Q to collect the messages that failed to process. ✅
- D. Subscribe the processing application to an Amazon simple notification service. Amazon SNS topic to receive notifications to process. Integrate the sender application to write to the SNS topic.

---

**60. A company runs an environment where data is stored in an Amazon S3 bucket. The objects are accessed frequently throughout the day. The company has strict data encryption requirements for data that is stored in the S3 bucket. The company currently uses AWS key management service. AWSKMS for encryption. The company wants to optimize costs associated with encrypting S3 objects without making additional calls to AWSKMS. Which solution will meet these requirements?**
- A. Use serverside encryption with Amazon S3 managed keys SSE S3.
- B. Use an S3 bucket key for serverside encryption with AWS KMS keys S SKMS on the new objects. ✅
- C. Use clientside encryption with AWS KMS customer managed keys.
- D. Use serverside encryption with customerp provided keys s stored in AWS KMS.

---

**61. A company's web application is running on Amazon EC2 instances behind an application load balancer. The company recently changed its policy which now requires the application to be accessed from one specific country only. Which configuration will meet this requirement?**
- A. A configure the security group for the EC2 instances. B configure the security group on the application load balancer.
- C. Configure AWS WAF on the application load balancer in a VPC. ✅
- D. Configure the network ACL for the subnet that contains the EC2 instances.

---

**62. A company needs to store data in Amazon S3 and must prevent the data from being changed. The company wants new objects that are uploaded to Amazon S3 to remain unchangeable for a non-specific amount of time until the company decides to modify the objects. Only specific users in the company's AWS account can have the ability 10 delete the objects. What should a solutions architect do to meet these requirements?**
- A. Create an S3 glacier vault. Apply a write once read many worm vault lock policy to the objects.
- B. Create an S3 bucket with S3 object lock enabled. Enable versioning. Set a retention period of 100 years. Use governance mode as the S3 bucket's default retention mode for new objects.
- C. Create an S3 bucket. Use AWS Cloud Trail to track any S3 API events that modify the objects. Upon notification, restore the modified objects from any backup versions that the company has.
- D. Create an S3 bucket with S3 object lock enabled. Enable versioning. Add a legal hold to the objects. Add the S3. Put object legal hold permission to the IM policies of users who need to delete the objects. ✅

---

**63. A company is running a publicly accessible serverless application that uses Amazon API gateway and AWS Lambda. The application's traffic recently spiked due to fraudulent requests from botnetss. Which steps should a solutions architect take to block requests from unauthorized users?**
- A. Choose two. create a usage plan with an API key that is shared with genuine users only. ✅
- B. Integrate logic within the Lambda function to ignore the requests from fraudulent IP addresses.
- C. Implement an AWS WAF rule to target malicious requests and trigger actions to filter them out.
- D. Convert the existing public API to a private API. Update the DNS records to redirect users to the new API endpoint.
- E. Create an IM role for each user attempting to access the API. A user will assume the role when making the API call.

---

**64. A company uses a three- tier web application to provide training to new employees. The application is accessed for only 12 hours every day. The company is using an Amazon RDS for MySQL DB instance to store information and wants to minimize costs. What should a solutions architect do to meet these requirements?**
- A. Configure an IM policy for AWS systems manager session manager. Create an IM role for the policy. Update the trust relationship of the role. Set up automatic start and stop for the DB instance.
- B. Create an Amazon Elastic Cache for Reddis cache cluster that gives users the ability to access the data from the cache when the DB instance is stopped. Invalidate the cache after the DB instance is started.
- C. Launch an Amazon EC2 instance. Create an IM RO that grants access to Amazon RDS. Attach the RO to the EC2 instance. Configure a cron job to start and stop the EC2 instance on the desired schedule.
- D. Create AWS Lambda functions to start and stop the DB instance. Create Amazon event bridge. Amazon CloudWatch events scheduled rules to invoke the Lambda functions. Configure the Lambda functions as event targets for the rules. ✅

---

**65. A company runs an application in a private subnet behind an application load balancer ALB in a VPC. The VPC has an NAT gateway and an internet gateway. The application calls the Amazon S3 API to store objects. According to the company's security policy, traffic from the application must not travel across the internet. Which solution will meet these requirements most cost effectively?**
- A. Configure an S3 interface endpoint. Create a security group that allows outbound traffic to Amazon S3.
- B. Configure an S3 gateway endpoint. Update the VPC route table to use the endpoint. ✅
- C. Configure an S3 bucket policy to allow traffic from the elastic IP address that is assigned to the NAT gateway.
- D. Create a second NAT gateway in the same subnet where the legacy application is deployed. Update the VPC route table to use the second NAT gateway.

---
