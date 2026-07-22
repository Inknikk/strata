# SAA-C03 Real Exam Bank 3 (Q131-Q195)

**1. An e-commerce company is building a distributed application that involves several serverless functions and AWS services to complete order processing tasks. These tasks require manual approvals as part of the workflow. A solution's architect needs to design an architecture for the order processing application. The solution must be able to combine multiple AWS Lambda functions into responsive serverless applications. The solution also must orchestrate data and services that run on Amazon EC2 instances, containers, or on premises servers. Which solution will meet these overhead?**
- A. A use AWS step functions to build the application ✅
- B. Integrate all the application components in an AWS glue job.
- C. Use Amazon simple Q service Amazon SQS to build the application.
- D. Use AWS Lambda functions and Amazon Event Bridge events to build the application.

---

**2. A company is planning to store data on Amazon RDSDB instances. The company must encrypt the data at rest. What should a solutions architect do to meet this requirement?**
- A. Create a key in AWS key management service AWSKMS. Enable encryption for the DB instances. ✅
- B. Create an encryption key. Store the key in AWS secrets manager. Use the key to encrypt the DB instances.
- C. Generate a certificate in AWS certificate manager ACM. Enable SSL/TLS on the DB instances by using the certificate.
- D. Generate a certificate in AWS identity and access management. I am enable SSL/TLS certificate.

---

**3. A company is building a solution that will report Amazon EC2 autoscaling events across all the applications in an AWS account. The company needs to use a serverless solution to store the EC2 autoscaling status data in Amazon S3. The company then will use the data in Amazon S3 to provide near real-time updates in a dashboard. The solution must not affect the speed of EC2 instance launches. How should the company move the data to Amazon S3 to meet these requirements?**
- A. Use an Amazon CloudWatch metric stream to send the EC2 autoscaling status data to Amazon Kinesis data fire hose. Store the data in Amazon S3 ✅
- B. Launch an Amazon EMR cluster to collect the EC2 autoscaling status data and send the data to Amazon Kinesis data fire hose. Store the data in Amazon S3.
- C. Create an Amazon event bridge rule to invoke an AWS Lambda function on a schedule. Configure the Lambda function to send the EC2 autoscaling status data directly to Amazon S3.
- D. Use a bootstrap script during the launch of an EC2 instance to install Amazon Kinesis agent. Configure Kinesis agent to collect the EC2 Store the data in Amazon S3.

---

**4. A company is launching a new application deployed on an Amazon elastic container service Amazon ECS cluster and is using the Fargate launch type for ECS tasks. The company is monitoring CPU and memory usage because it is expecting high traffic to the application upon its launch. However, the company wants to reduce costs when utilization decreases. What should a solutions architect recommend?**
- A. Use Amazon EC2 autoscaling to scale at certain periods based on previous traffic patterns.
- B. Use an AWS Lambda function to scale Amazon ECS based on metric breaches that trigger an Amazon CloudWatch alarm.
- C. Use Amazon EC2 autoscaling with simple scaling policies to scale when ECS metric breaches trigger an Amazon CloudWatch alarm.
- D. Use AWS application autoscaling with target tracking alarm. ✅

---

**5. A company's application runs on Amazon EC2 instances behind an application load balancer ALB. The instances run in an Amazon EC2 autoscaling group across multiple availability zones. On the first day of every month at midnight, the application becomes much slower when the month-end financial calculation batch runs. This causes the CPU utilization of the EC2 instances to immediately peak to 100% which disrupts the application. What should a solutions architect recommend to ensure the application is able to handle the workload and avoid downtime?**
- A. Configure an Amazon CloudFront distribution in front of the ALB.
- B. Configure an EC2 autoscaling simple scaling policy based on CPU utilization.
- C. Configure an EC2 autoscaling scheduled scaling policy based on the monthly schedule. ✅
- D. Configure Amazon Elastic Cache to remove some of the workload from the EC2 instances.

---

**6. A company's order system sends requests from clients to Amazon EC2 instances. The EC2 instances process the orders and then store the orders in a database on Amazon RDS. Users report that they must reprocess orders when the system fails. The company wants a resilient solution that can process orders automatically if a system outage occurs. What should a solutions architect do to meet these requirements?**
- A. Move the EC2 instances into an autoscaling group. Create an Amazon event bridge. Amazon CloudWatch events rule to target an Amazon Elastic Container Service. Amazon ECS. Task
- B. Move the EC2 instances into an autoscaling group behind an application load balancer ALB. Update the order system to send messages to the ALB endpoint.
- C. Move the EC2 instances into an autoscaling group. Configure the order system to send messages to an Amazon simple Q service. Amazon SQS Q. Configure the EC2 instances to consume messages from the Q. ✅
- D. Create an Amazon simple notification service Amazon SNS topic. Create an AWS Lambda function and subscribe the function to the SNS topic. Configure the order system to send messages to the SNS topic. Send a command to the EC2 instances to process the messages by using AWS systems manager run command.

---

**7. An application runs on Amazon EC2 instances in private subnets. The application needs to access an Amazon Dynamo DB table. What is the most secure way to access the table while ensuring that the traffic does not leave the AWS network?**
- A. Use a VPC endpoint for Dynamo DB. ✅
- B. Use a NAT gateway in a public subnet.
- C. Use a NAT instance in a private subnet.
- D. Use the internet gateway attached to the VPC.

---

**8. A company uses AWS organizations to create dedicated AWS accounts for each business unit to manage each business unit's account independently upon request. The root email recipient missed a notification that was sent to the root user email address of one account. The company wants to ensure that all future notifications are not missed. Future notifications must be limited to account administrators. Which solution will meet these requirements?**
- A. Configure the company's email server to forward notification email messages that are sent to the AWS account root user email address to all users in the organization.
- B. Configure all AWS account root user email addresses as distribution lists that go to a few administrators who can respond to alerts. Configure AWS account alternate contacts in the AWS organizations console or programmatically. ✅
- C. Configure all AWS account root user email messages to be sent to one administrator who is responsible for monitoring alerts and forwarding those alerts to the appropriate groups.
- D. Configure all existing AWS accounts and all newly created accounts to use the same root user email address. Configure AWS account alternate contacts in the AWS organizations console or programmatically.

---

**9. An application development team is designing a micros service that will convert large images to smaller compressed images. When a user uploads an image through the web interface, the microser should store the image in an Amazon S3 bucket, process and compress the image with an AWS Lambda function, and store the image in its compressed form in a different S3 bucket. A solution's architect needs to design a solution that uses durable stateless components to process the images automatically. Which combination of actions will meet these requirements?**
- A. Choose two. a create an Amazon simple Q service Amazon SQSQ. Configure the S3 bucket to send a notification to the SQSQ when an image is uploaded to the S3 bucket. ✅
- B. Configure the Lambda function to use the Amazon simple Q service Amazon SQS Q as the invocation source. When the SQS message is successfully processed, delete the message in the queue. ✅
- C. Configure the Lambda function to monitor the S3 bucket for new uploads. When an uploaded image is detected, write the file name to a text file in memory and use the text file to keep track of the images that were processed. Daunch and Amazon EC2 instance to monitor an Amazon simple Q service. Amazon SQS Q. When items are added to the que, log the file name in a text file on the EC2 instance and invoke the Lambda function.
- E. Configure an Amazon Event Bridge, Amazon CloudWatch events event to monitor the S3 bucket. When an image is uploaded, send an alert to an Amazon simple notification service. Amazon SNS topic with the application owner's email address for further processing.

---

**10. A company is designing an application. The application uses an AWS Lambda function to receive information through Amazon API gateway and to store the information in an Amazon Aurora PostgreSQL database. During the proof of concept stage, the company has to increase the lambda quotas significantly to handle the high volumes of data that the company needs to load into the database. A solution's architect must recommend a new design to improve scalability and minimize the configuration effort. Which solution will meet these requirements?**
- A. A refactor the lambda function code to Apache Tomcat code that runs on Amazon EC2 instances. Connect the database by using native Java database connectivity JDBC drivers.
- B. Change the platform from Aurora to Amazon Dynamo Drovision a DynamoDB accelerator DAX cluster. Use the DAX client SDK to point the existing DynamoDB API calls at the DAX cluster.
- C. Set up two Lambda functions. Configure one function to receive the information. Configure the other function to load the information into the database. Integrate the lambda functions by using Amazon simple notification service Amazon SNSD. the Lambda functions by using an Amazon simple Q service. Amazon SQSQ.

---

**11. A company wants to run an in-memory database for a latency sensitive application that runs on Amazon EC2 instances. The application processes more than 100,000 transactions each minute and requires high network throughput. A solution's architect needs to provide a cost-effective network design that minimizes data transfer charges. Which solution meets these requirements?**
- A. Launch all EC2 instances in the same availability zone within the same AWS region. Specify a placement group with cluster strategy when launching EC2 instances. ✅
- B. Launch all EC2 instances in different availability zones within the same AWS region. Specify a placement group with partition strategy when launching EC2 instances.
- C. Deploy an autoscaling group to launch EC2 instances in different availability zones based on a network utilization target.
- D. Deploy an autoscaling group with a step scaling policy to launch EC2 zones.

---

**12. A company is developing a real-time multiplayer game that uses UDP for communications between the client and servers in an autoscaling group. Spikes in demand are anticipated during the day. So, the game server platform must adapt accordingly. Developers want to store gamer scores and other non- relational data in a database solution that will scale without intervention. Which solution should a solutions architect recommend?**
- A. Use Amazon Route 53 for traffic distribution and Amazon Aurora Serverless for data storage.
- B. Use a network load balancer for traffic distribution and Amazon DynamoDB on demand for data storage. ✅
- C. Use a network load balancer for traffic distribution and Amazon Aurora global database for data storage.
- D. Use an application load balancer for traffic distribution and Amazon DynamoDB global tables for data storage.

---

**13. A company runs an application on a group of Amazon Linux EC2 instances. For compliance reasons, the company must retain all application log files for 7 years. The log files will be analyzed by a reporting tool that must be able to access all the files concurrently. Which storage solution meets these Amazon Elastic Block Store, Amazon EBS.**
- A. B Amazon Elastic File System, Amazon EFS. ✅
- C. Amazon EC2 instance store.
- D. Amazon S3.

---

**14. **
- A. question
- C. Amazon EC2 instance store. This is an incorrect solution. An EC2 instance store provides temporary block level storage for an instance. This storage is ephemeral meaning the data is lost when the instance is stopped, terminated or if the underlying host fails. It is completely unsuitable for the seven-year retention requirement for compliance.
- D. Amazon S3 because it is the only option that meets all requirements for long-term retention, concurrent access, and cost effectiveness. ✅

---

**15. A company hosts its static website by using Amazon S3. The company wants to add a contact form to its web page. The contact form will have dynamic serverside components for users to input their name, email address, phone number, and user message. The company anticipates that there will be fewer than 100 site visits each month. Which solution will meet these Host a dynamic contact form page in Amazon Elastic Container Service Amazon ECS.**
- A. Set up Amazon simple email service Amazon SCS to connect to any thirdparty email provider.
- B. Create an Amazon API simple email service Amazon SCES. ✅
- C. Convert the static web page to dynamic by deploying Amazon lightsale. Use clientside scripting to build the contact form. Integrate the form with Amazon workmail. lights provides virtual private servers with a fixed monthly cost. While simple to use, it requires a server to run 24/7. This fixed cost, however small, will be more expensive than the pay-per-view serverless model in option B, especially since the server would be idle almost all the time.
- D. Create a T2.micro Amazon EC2 instance. Deploy a LAMP, Linux, Apache, MySQL, PHP/Pearl, Amazon Workmail. This is an incorrect solution. Similar to light sail, this approach requires an EC2 instance to run continuously incurring costs regardless of traffic. This is not the most cost-effective solution for a workload that is invoked less than 100 times a month. It also adds the operational overhead of managing the instance OS and software stack. Therefore, the correct solution is

---

**16. A company wants to move its application to a serverless solution. The serverless solution needs to analyze existing and new data by using SQL. The company stores the data in an Amazon S3 bucket. The data requires encryption and must be replicated to a different AWS region. overhead?**
- A. Create a new S3 bucket. Load the data into the new S3 bucket. Use S3 cross region replication CRR to replicate encrypted objects to an S3 bucket in another region. Use serverside encryption with AWS KMS multi-reion keys. S SSKMS. Use Amazon Athena to query the data. ✅
- B. encryption with AWS KMS multi-reion keys s use Amazon RDS to query the data. This is an incorrect solution for multiple reasons. In addition to the unnecessary data migration and higher overhead encryption method from option A, it suggests using Amazon RDS. RDS is a relational database service, not a serverless query engine for data in S3. Using RDS would require setting up a database instance and loading the data from S3 into it, which is a significant operational burden and directly contradicts the goal of a serverless solution with low overhead.
- C. Load the data into the existing S3 bucket. Use Amazon Athena to query the data. This is the correct solution. It uses the existing S3 bucket avoiding any data migration overhead. It uses SSES S3 which is the simplest encryption method where AWS handles all key management automatically resulting in zero operational overhead for encryption. It uses S3 cross region replication which works seamlessly with SSE3. Finally, it uses Amazon Athena, which is a fully serverless service designed specifically to run SQL queries on data directly in S3. This combination meets all requirements with the absolute least operational overhead.
- D. Load the data into the existing S3 bucket. Use managed encryption keys, SSE, S3. Use Amazon RDS to query the data. This is an incorrect solution. While it correctly uses the existing bucket and the lowest overhead encryption ses3, it incorrectly proposes using Amazon RDS. As explained for option B, RDS is not the right tool for this task. It's not serverless for this use case and would introduce significant operational complexity to load and query the data. CRR to replicate encrypted objects to an Amazon Athena to query the data.

---

**17. A company currently stores 5 terabytes of data in on premises block storage systems. The company's current storage solution provides limited space for additional data. The company runs applications on premises that must be able to retrieve frequently accessed data with low latency. The company requires a cloud-based storage solution. requirements with the most operational efficiency?**
- A. Use Amazon S3 file gateway. integrate S3 file gateway with SMB file system. This is an incorrect solution. The existing on-remises system is block storage and applications are likely configured to use block protocols like ISCSI. An S3 file gateway provides file level access SMB or NFS, not block level access. This would be incompatible without changing the applications.
- B. Use an AWS storage volumes as ISCSI targets. ✅
- C. Use an AWS storage gateway volume gateway with stored volumes as ISCSI targets. this provides the correct ISCSI block interface, the stored volumes mode requires the entire data set to be stored on premises. It only asynchronously backs up snapshots of the data to S3. This does not solve the primary problem stated in the question, which is the limited space on the on- premises storage system.
- D. Use an AWS storage gateway. Tape gateway. integrate tape gateway with the on- premises applications to store virtual tapes in Amazon S3. This is an incorrect solution. A tape gateway is designed as a cloud-based replacement for physical tape backup and archival systems. It is not intended for primary storage or for providing low latency access to active application data. It serves a backup and archival purpose which is not the use case described. Therefore, the correct solution is

---

**18. A solutions architect is creating a new Amazon CloudFront distribution for an application. Some of the information submitted by users is sensitive. The application uses HTTPS but needs another layer of security. The sensitive information should be protected throughout the entire application stack and access to the information should be restricted to certain applications. Which action should the solutions architect take?**
- A. Configure a CloudFront signed URL. ✅
- B. Configure a CloudFront signed cookie.
- C. Configure a CloudFront field level encryption profile.
- D. Configure CloudFront and set the origin protocol policy setting to HTTPS only for the viewer protocol policy.

---

**19. A medical research lab produces data that is related to a new study. The lab wants to make the data available with minimum latency to clinics across the country for their on- premises file-based applications. The data files are stored in an Amazon S3 bucket that has readonly permissions for each clinic. What should a solutions architect recommend to meet these requirements?**
- A. Deploy an AWS storage gateway file gateway as a virtual machine VM on premises at each clinic. This is the correct solution. An AWS storage gateway file gateway provides a standard file interface NFS or SMB that on premises applications can easily connect to. It uses the central S3 bucket as its backend storage. Crucially, it maintains a local cache of recently and frequently accessed files. By deploying a gateway at each clinic, the applications at that clinic can access the cached files with minimum latency directly addressing the core requirement. ✅
- B. Migrate the files to each clinic's on premises applications by using AWS data sync for processing. This is an incorrect solution. AWS data sync is a tool for migrating or replicating data not for providing real-time access. It would create separate copies of the data at each clinic which would need to be managed and kept up to date. This does not provide a seamless low latency access layer to the central S3 bucket.
- C. deploy an AWS storage gateway volume premises at each clinic. This is an incorrect solution. The requirement is for on premises file-based applications. A volume gateway provides block level storage via the ISCSI protocol, not file level access. While you can build a file system on top of a block volume, the file gateway is the purpose-built solution for providing a direct file share, making it the more appropriate and simpler choice.
- D. Attach an Amazon elastic file system, Amazon EFS file system to each clinic's on premises servers. This is an incorrect solution. First, the data is in S3, not EFS, so this would require a data migration step. Second, accessing a cloud-based file system like EFS from on premises locations over the internet or a VPN would introduce significant network latency, failing the minimum latency requirement. The local cache provided by the storage gateway is designed specifically to avoid this problem. deploy an AWS storage gateway file premises at each clinic.

---

**20. A company runs an application on a large fleet of Amazon EC2 instances. The application reads and writes entries into an Amazon DynamoDB table. The size of the DynamoDB table continuously grows, but the application needs only data from the last 30 days. The company needs a solution that minimizes cost and development effort. Which solution meets these requirements?**
- A. Use an AWS cloud for template to deploy the complete solution. Redeploy the cloud for stack every 30 days and delete the original stack. This is an incorrect solution. This approach is extremely disruptive and would cause significant application downtime. It would also result in the loss of all data including the most recent 30 days unless a complex and costly data migration strategy was implemented. This would be a high-cost, high effort and high-risk solution.
- B. 
- C. Configure Amazon DynamoDB streams to invoke an AWS Lambda function. Configure the Lambda function to delete items in the table that are solution. This architecture is not logical for the task. A Dynamo DB stream triggers a Lambda function when an item is created. modified or deleted. Triggering a function on item creation is not an efficient way to find and delete other older items. The function would still need to perform costly scan operations on the table, just like the script in option
- D. Extend the attribute as the TTL attribute. ✅

---

**21. A company is building an application in the AWS cloud. The application will store data in Amazon S3 buckets in two AWS regions. The company must use an AWS key management service AWS KMS customer managed key to encrypt all data that is stored in the S3 buckets. The data in both S3 buckets must be encrypted and decrypted with the same KMS key. The data and the key must be stored in each of the two regions. overhead?**
- A. Create an S3 bucket in each region. Configure the S3 buckets to use serverside encryption with Amazon S3 managed encryption keys. S SSE S3. configure replication between the S3 buckets. This is an incorrect solution. The requirement is to use a customer-managed key. SSES3 uses keys that are managed by AWS, not the customer.
- B. Create a customer-man-managed client side encryption. Thanks for watching. If you found this video interesting and helpful, please like, share, and subscribe to our channel. See you in the next video. Happy learning. ✅
- C. Create a customer-managed KMS key and an S3 bucket in each region. Configure the S3 buckets to use serverside encryption S SSE S3 configure replication between the S3 buckets. This is an incorrect solution because it specifies using SSE S3 which does not use a customer-managed key. This contradicts the requirements.
- D. Create a customer-managed KMS key and an S3 bucket in each region. Configure the S3 buckets to use serverside encryption with AWS KMS keys. S SK KMS The phrasing create a customer-managed KMS key in each region implies creating two separate single region keys. These would be distinct keys with different key IDs and material which violates the requirement to use the same KMS key for encryption and decryption in both regions. Therefore, the correct solution is

---

**22. A company is using AWS to design a web application that will process insurance quotes. Users will request quotes from the application. Quotes must be separated by quote type, must be responded to within 24 hours, and must not get lost. The solution must maximize operational efficiency and must minimize maintenance. Which solution meets these requirements?**
- A. Create multiple Amazon Kinesis data streams based on the quote type. This is an incorrect solution. Amazon Kinesis data streams is designed for high throughput real-time data streaming, which is more complex than what is required here. Managing shards and using the KCL adds operational overhead that is unnecessary for a simple task processing workflow. This does not meet the goal of minimizing maintenance.
- B. Create an AWS Lambda function and an Amazon simple notification service Amazon SNS topic for each quote type. This is an incorrect solution. While it could work, creating a separate SNS topic and Lambda function for every quote type is not operationally efficient. As the number of quote types grows, the number of resources to manage and deploy increases linearly, which does not minimize maintenance.
- C. notification service Amazon SNS topic. own SQSQ. ✅
- D. Create multiple Amazon Kinesis data fire hose delivery streams to an Amazon open search service cluster. This is an incorrect solution. Kinesis data fire hose and open search service are designed for data ingestion and analytics, not for application task queuing. Using open search as a message cue would be an inefficient and overly complex anti-attern. This architecture is not suited for the required task and would have high operational overhead. Therefore, the correct solution is

---

**23. A gaming company hosts a browserbased application on AWS. The users of the application consume a large number of videos and images that are stored in Amazon S3. This content is the same for all users. The application has increased in popularity and millions of users worldwide accessing these media files. The company wants to provide the files to the users while reducing the load on the origin. Which solution meets these requirements most cost effectively?**
- A. Deploy an AWS Global Accelerator accelerator in front of the web servers. This is an incorrect solution. AWS Global Accelerator is a networking service that optimizes the network path from users to your application endpoints. It does not cache content. Every user request for an image or video would still travel to the origin S3 bucket. So, this would not reduce the origin load.
- B. Deploy an Amazon CloudFront web distribution in front of the S3 bucket. ✅
- C. Deploy an Amazon Elastic for Reddus instance in incorrect solution. Amazon Elasticache is an in-memory caching service used to speed up back-end operations such as caching database queries or session data. It is not designed to store and deliver large static files like videos and images to end users over the internet.
- D. Deploy an Amazon elastic for me instance in front of the web servers. This is an incorrect solution. Similar to elastic cache for reddus, mem is a backend inmemory caching system. It is not a CDN and cannot be used to serve static content to a global audience. Therefore, the correct solution is

---

**24. A hospital is designing a new application that gathers symptoms from patients. The hospital has decided to use Amazon simple Q service, Amazon SQS and Amazon simple notification service, Amazon SNS in the architecture. A solutions architect is reviewing the infrastructure design. Data must be encrypted at rest and in transit. Only authorized personnel of the hospital should be able to access the data. Which combination of steps should the solutions architect take to meet these requirements?**
- A. Turn on serverside encryption on the SQS components. Update the default key policy. This is an incorrect solution. The term default key policy is ambiguous when using the default AWS managed SQS key. You cannot modify its key policy. To have granular control over key permissions, you must use a customer-managed key which is not specified here. ✅
- B. Turn on serverside encryption on the SNS components by using an AWS key management service. AWSKMS authorized principles. This is a correct solution for the SNS part. It addresses encryption at rest by using SSE with a customer-man-managed KMS key. Crucially, it uses the KMS key policy as the mechanism to control who can use the key for encryption/ decryption, which is the correct way to restrict access to the data to authorize personnel.
- C. Turn on encryption on the SNS components. Set a condition in the topic policy to allow only encrypted connections over TLS. This is an incorrect solution. While enforcing TLS in the topic policy is a valid way to handle encryption in transit, this option is vague about encryption at rest and doesn't correctly describe the access control mechanism for the encryption key itself. Option B is a more complete and precise solution for securing SNS. D turn on serverside encryption on the SQS components by connections over TLS. This is a correct solution for the SQS part. It covers all requirements. Encryption at rest using a customer-managed KMS key. Access control using a key policy to restrict key usage and encryption in transit enforcing TLS via the Q policy.
- D. Turn on serverside encryption on the SQS components by using an AWS key authorized principles. Set a condition in the Q policy to allow only encrypted connections over TLS.
- E. Turn on serverside encryption on the SQS components. Apply an IM policy to restrict key usage. This is an incorrect solution. The primary and most direct way to control permissions for a KMS key is through its key policy. While IM policies can also be used, the key policy is the central authority. Relying on an IM policy alone without mentioning the key policy is an incomplete approach. Options B and D correctly identify the key policy as the proper control mechanism. Therefore, the correct solutions are B and D as they provide complete and correct security configurations for both the SNS and SQS components respectively.

---

**25. A company runs a containerized application on a Kubernetes cluster in an on- premises data center. The company is using a MongoDB database for data storage. The company wants to migrate some of these environments to AWS, but no code changes or deployment method changes are possible at this time. The company needs a solution that minimizes operational overhead. Which solution meets these requirements?**
- A. Use Amazon Elastic Container Service Amazon ECS with Amazon EC2 worker nodes for compute and MongoDB on EC2 for data storage.
- B. Use Amazon Elastic Container Service, Amazon ECS with AWS Fargate for compute and Amazon DynamoDB for data storage.
- C. Use Amazon Elastic Kubernetes Service, Amazon EKS with Amazon EC2 worker nodes for compute and Amazon DynamoDB for data storage.
- D. Use Amazon elastic kubernetes service Amazon EKS with AWS Fargate for compute and Amazon document DB with MongoDB compatibility for data storage. ✅

---

**26. A company hosts a web application on multiple Amazon EC2 instances. The EC2 instances are in an autoscaling group that scales in response to user demand. The company wants to optimize cost savings without making a long-term commitment. Which EC2 instance purchasing option should a solutions architect recommend to meet these requirements?**
- A. A dot dedicated instances only. B dot ondemand instances only.
- C. A mix of ondemand instances and spot instances. D dot. A mix of ondemand instances and reserved instances. ✅

---

**27. The customers of a finance company request appointments with financial advisers by sending text messages. A web application that runs on Amazon EC2 instances accepts the appointment requests. The text messages are published to an Amazon simple Q service, Amazon SQS Q through the web application. Another application that runs on EC2 instances then sends meeting invitations and meeting confirmation email messages to the customers. After successful scheduling, this application stores the meeting information in an Amazon DynamoDB database. As the company expands, customers report that their meeting invitations are taking longer to arrive. What should a solutions architect recommend to resolve this issue?**
- A. Add a DynamoDB accelerator DAX cluster in front of the DynamoDB database.
- B. add an Amazon API gateway API in front of the web application that accepts the appointment requests. This is an incorrect solution. The bottleneck is not with the web application that receives the requests. It's with the backend application that processes them. Putting an API gateway in front of the web application will not increase the processing capacity of the backend system.
- C. Add an Amazon CloudFront distribution. set the origin as the web application that accepts the appointment requests. This is an incorrect solution. Amazon CloudFront is a content delivery network CDN used to cache and accelerate the delivery of web content. It is irrelevant to the performance of a back-end message processing application.
- D. Add an autoscaling group for the application based on the depth of the SQSQ. ✅

---

**28. An e-commerce company has an order processing application that uses Amazon API gateway and an AWS Lambda function. The application stores data in an Amazon Aurora PostgreSQL database. During a recent sales event, a sudden surge in customer orders occurred. Some customers experienced timeouts and the application did not process the orders of those customers. A solutions architect determined that the CPU utilization and memory utilization were high on the database because of a large number of open connections. The solutions architect needs to prevent the timeout errors while making the least possible changes to the application. Which solution will meet these requirements?**
- A. Configure provisioned concurrency for the Lambda function. Modify the database to be a global database in multiple AWS regions.
- B. Use Amazon RDS proxy to endpoint. ✅
- C. Create a read replica for the database in a different AWS region. Use query string parameters in API gateway to route traffic to the read replica. This is an incorrect solution. A read replica is used to offload read traffic from the primary database. The order processing application is likely performing write operations which must go to the primary database. This solution doesn't address the connection limit on the primary database where writes occur.
- D. Migrate the data from Aurora PostgreSQL to Amazon DynamoDB by using AWS database migration service AWSDMS. Modify the Lambda function to use the DynamoDB table. This is an incorrect solution. While DynamoDB is well suited for serverless applications and would solve the connection issue, migrating from a relational database like PostgreSQL to a NoSQL database like DynamoDB is a major architectural change. It would require significant data remodeling and a complete rewrite of the application's data access logic which violates the least possible changes requirement. Therefore, the correct solution is

---

**29. A solutions architect has created two IM policies. Policy one and policy two. Both policies are attached to an IM group. A cloud engineer is added as an IM user to the IM group. Which action will the cloud engineer be able to perform?**
- A. Deleting IM users.
- B. Deleting directories. This is an incorrect solution. Policy 1 allows all directory service actions. DS asterisk which includes DS delete directory. However, policy 2 explicitly denies all delete actions in directory service DS delete asterisk in IM policy evaluation. An explicit deny always overrides an allow. Therefore, the user is blocked from deleting directories.
- C. Deleting Amazon EC2 instances. This is the correct solution. Policy 1 grants full access to all EC2 actions. EC2 asterisk which includes the permission to terminate instances. EC2 terminate instances. Policy 2 does not contain any statements that deny EC2 actions. Because there is an allow for this action and no explicit deny. The user is permitted to delete EC2 instances. ✅
- D. Deleting logs from Amazon CloudWatch logs. This is an incorrect solution. Policy one grants logs. Get asterisk and logs. Describe asterisk permissions. It does not grant permissions to delete logs such as logs. Delete log group or logs. Delete log. Since the action is not explicitly allowed, it is denied by default. Deleting Amazon EC2 instances.

---

**30. A company must migrate 20 terabytes of data from a data center to the AWS cloud within 30 days. The company's network bandwidth is limited to 15 megabits per second and cannot exceed 70% utilization. What should a solutions architect do to meet these requirements?**
- A. Use AWS Snowball. This is the correct solution. AWS Snowball is a physical data transport service that uses secure rugged devices to transfer large amounts of data. The company can order a Snowball device, load the 20 terabytes of data onto it locally at high speed, and ship it to AWS. This process easily fits within the 30-day timeline and completely bypasses the slow network connection. ✅
- B. Use AWS Data Sync. This is an incorrect solution. AWS Data Sync is a network-based data transfer service. While it can optimize and accelerate transfers, it is still fundamentally limited by the available network bandwidth. Since the network is too slow to meet the deadline, data sync is not a viable option.
- C. Use a secure VPN connection. This is an incorrect solution. A VPN provides a secure tunnel for data transfer over the internet, but does not increase the network bandwidth. The transfer would still be limited by the 15 megabits per second connection and would fail to meet the 30-day deadline.
- D. Use Amazon S3 transfer acceleration. This is an incorrect solution. S3 transfer acceleration optimizes the network path over the AWS global network to reduce latency, but it cannot overcome the initial bandwidth bottleneck at the company's data center. The transfer speed would still be limited by the 15 megabits per second connection. Therefore, the correct solution is a use AWS snowball.

---

**31. A company has hired a solutions architect to design a reliable architecture for its application. The application consists of one Amazon RDSDB instance and two manually provisioned Amazon EC2 instances that run web servers. The EC2 instances are located in a single availability zone. An employee recently deleted the DB instance and the application was unavailable for 24 hours as a result. The company is concerned with the overall reliability of its environment. What should the solutions architect do to maximize reliability of the application's infrastructure?**
- A. Delete one EC2 instance and enable termination protection on the other EC2 instance. Update the DB instance to be multi-AZ and enable deletion protection.
- B. Update the DB deletion protection. Place the EC2 instances behind an application load balancer and run them in an EC2 availability zones. ✅
- C. create an additional DB instance along with an Amazon API gateway and an AWS Lambda function. Have the Lambda function write the data to the 2DB instances. This is an incorrect solution. This suggests a complex and unnecessary rearchitecture of the application. Manually managing rights to two databases via a Lambda function is not a reliable or standard way to achieve database high availability. RDS already provides this as a managed feature. Multi-AZ. This approach doesn't solve the EC2 single point of failure issue.
- D. Place the EC2 instances in an EC2 autoscaling group that has multiple subnets located in multiple availability zones. Use spot instances instead of ondemand instances. Update the DB instance to be multi-AZ and enable deletion protection. This is an incorrect solution. Most of the steps are correct, but the recommendation to use spot instances is a flaw. Spot instances can be interrupted at any time, which can impact availability. For an application where the goal is to maximize reliability, using ondemand or reserved instances is a more stable choice than spot instances. Therefore, the correct solution is

---

**32. A company runs a public three- tier web application in a VPC. The application runs on Amazon EC2 instances across multiple availability zones. The EC2 instances that run in private subnets need to communicate with a license server over the internet. The company needs a managed solution that minimizes operational maintenance. Which solution meets these requirements. Provision a NAT instance in a public subnet.**
- A. Modify each private subnet's route table with a default route that points to the NAT instance.
- B. Provision a NAT instance in a private incorrect solution for two reasons. First, a NAT instance requires high operational maintenance. Second, a NAT device must be placed in a public subnet to have a route to the internet. Placing it in a private subnet would make it non-functional.
- C. Provision a NAT gateway. ✅
- D. Provision a NAT gateway in a private subnet. Modify each private subnet's route table with a gateway. This is an incorrect solution. While a NAT gateway is the correct managed service, it must be deployed in a public subnet that has a route to an internet gateway. Placing it in a private subnet would prevent it from accessing the internet. Therefore, the correct solution is

---

**33. An Amazon EC2 instance is located in a private subnet in a new VPC. This subnet does not have outbound internet access, but the EC2 instance needs the ability to download monthly security updates from an outside vendor. What should a solutions**
- A. Create an internet gateway and attach it to the VPC. Configure the private subnet route table to use the internet gateway as the default route. This is an incorrect solution. The action of pointing a subnet's default route to an internet gateway is what defines a subnet as public, not private. This would expose the instance to the internet, violating the requirement that it remains in a private subnet.
- B. Create a NAT gateway and place it in a public subnet. to use the NAT gateway as the default route. This is the correct solution. ANAT gateway is a managed AWS service that allows instances in a private subnet to connect to the internet. The NAT gateway itself must be placed in a public subnet, one with a route to an internet gateway so it can forward traffic. The private subnets's route table is then configured to send its internetbound traffic through the NAT gateway. This architecture perfectly meets all requirements. ✅
- C. Create a NAT route. This is an incorrect solution. ANAT device, whether an instance or a gateway, cannot function if it is placed in the private subnet it is supposed to serve because that private subnet has no path to the internet.
- D. Create an VPC. Create a NAT instance and place it in the same subnet where the EC2 instance is located. Configure the private subnet route table to use the internet gateway as the default route. This is an incorrect solution because it contains two errors. First, it places the NAT instance in the private subnet where it cannot function. Second, it configures the private subnet's route table to point to an internet gateway which would make it a public subnet. Create a NAT gateway and place it in a public subnet. Configure the private subnet route table to use the NAT gateway as the default route.

---

**34. A company wants to migrate its MySQL database from on premises to AWS. The company recently experienced a database outage that significantly impacted the business. To ensure this does not happen again, the company wants a reliable database solution on AWS that minimizes data loss and stores every transaction on at least two nodes. Which solution meets these requirements?**
- A. create an Amazon RDSDB instance with synchronous replication to three nodes in three availability zones. This is an incorrect solution. Amazon RDS for MySQL does not offer a feature for synchronous replication to three nodes. This describes a configuration that is not available for this service.
- B. Create an Amazon RDS MySQLDB instance with multi-AZ functionality enabled to synchronously replicate the data. ✅
- C. create an Amazon RDS MySQLDB instance replicates the data. This is an incorrect solution. Replication to an Amazon RDS read replica is asynchronous, not synchronous. This means there can be a delay replica lag and in the event of a primary instance failure, the most recent transactions could be lost.
- D. Create an Amazon EC2 instance with a MySQL engine installed that triggers an AWS Lambda function to synchronously replicate the data to an Amazon RDS MySQL DB instance. This is an incorrect solution. This describes a complex custombuilt and unreliable solution. It goes against best practices to build a manual replication system when AWS provides a robust fully managed solution like RDS Multi-AZ. This approach would have high operational overhead and be prone to failure. Therefore, the correct solution is

---

**35. A company owns an asynchronous API that is used to ingest user requests and based on the request type dispatch requests to the appropriate microser for processing. The company is using Amazon API gateway to deploy the API front end and an AWS Lambda function that invokes Amazon DynamoDB to store user requests before dispatching them to the processing microservices. The company provisioned as much DynamoDB throughput as its budget allows. But the company is still experiencing availability issues and is losing user requests. What should a solutions architect do to address this issue without impacting existing users?**
- A. Add throttling on the API gateway with serverside throttling limits.
- B. Use DynamoDB accelerator, DAX, and Lambda to buffer rights to DynamoDB. This is an incorrect solution. DAX is an in-memory cache for DynamoDB that is primarily designed to accelerate read operations. It does not act as a buffer for write operations to smooth out traffic spikes and would not prevent the underlying DynamoDB table from being throttled.
- C. Create a secondary index in DynamoDB for the table with the user requests. This is an incorrect solution. A secondary index is used to enable additional query patterns on a table. It is not related to the table's write capacity and would not help with throttling issues caused by a high volume of write requests.
- D. Use the Amazon Simple Q service, Amazon SQS, Q, and Lambda to buffer rights to Dynamo DB. ✅

---

**36. A company hosts a three- tier web application that includes a PostgreSQL database. The database stores the metadata from documents. The company searches the metadata for key terms to retrieve documents that the company reviews in a report each month. The documents are stored in Amazon S3. The documents are usually written only once, but they are updated frequently. The reporting process takes a few hours with the use of relational queries. The reporting process must not prevent any document modifications or the addition of new documents. A solution's architect needs to implement a solution to speed up the reporting process. Which solution will meet these requirements with the least amount of change to the application code?**
- A. Set up a new Amazon document DB with MongoDB compatibility cluster that includes a read replica. Scale the read replica to generate the reports. This is an incorrect solution. Migrating PostgreSQL to a NoSQL database like document DB would require a significant rewrite of the application's data access layer and reporting queries. This violates the requirement for the least amount of change.
- B. Set up a new Amazon Aurora Postgregqld DB cluster that includes an Aurora replica. Issue generate the reports. ✅
- C. Set up a new Amazon RDS for PostgreSQL multiazb instance. primary node. This is an incorrect solution. The secondary instance in a standard RDS multi-AZ configuration is a passive standby for high availability purposes only. Cannot be used to serve read traffic. Therefore, this solution is not technically feasible.
- D. Set up a new Amazon DynamoDB table to store the documents. Use a fixed write capacity to support new document entries. Automatically scale the read capacity to support the reports. This is an incorrect solution. Similar to option A, migrating from PostgreSQL to DynamoDB would be a major architectural change that would require extensive code modifications violating a key requirement of the question. Therefore, the correct solution is

---

**37. A company has a Windows-based application that must be migrated to AWS. The application requires the use of a shared Windows file system attached to multiple Amazon EC2 Windows instances that are deployed across multiple availability zones. What should a solutions architect do to meet this requirement?**
- A. Configure AWS storage gateway in volume gateway mode. Mount the volume to each Windows instance. This is an incorrect solution. An AWS storage gateway in volume gateway mode provides block storage iss not a file share. It is primarily used for hybrid cloud scenarios to connect on premises applications to AWS storage, not for providing a shared file system to EC2 instances.
- B. Configure Amazon instance. ✅
- C. Configure a file system by using Amazon elastic file system. Amazon EFS. Mount the EFS file system to each Windows instance. This is an incorrect solution. Amazon EFS provides a shared file system using the NFS protocol, which is the native standard for Linux systems. While it is possible to connect a Windows instance to an NFS share, it is not the native or recommended approach. FSX for Windows File Server is the purpose-built service for Windows workloads.
- D. Configure an Amazon Elastic Block Store. Amazon EBS volume with the required size. Attach each EC2 instance to the volume. Mount the file system within the volume to incorrect solution. Standard Amazon EBS volumes provide block storage and can only be attached to a single EC2 instance at a time. While a feature called EBS multiattach exists, it is for specific use cases and does not provide a native shared file system like a Windows network drive. Therefore, the correct solution is

---

**38. A media company uses Amazon CloudFront for its publicly available streaming video content. The company wants to secure the video content that is hosted in Amazon S3 by controlling who has access. Some of the company's users are using a custom HTTP client that does not support cookies. Some of the company's users are unable to change the hard-coded URLs that they are using for access. Which services or methods will meet these requirements with the least impact to the users?**
- A. Choose two. Signed cookies, ✅
- B. To support both user groups, the company must implement both signed cookies for users with hard-coded URLs and signed URLs for users with clients that don't support cookies. ✅
- C. AWS AppSync. This is an incorrect solution. AWS AppSync is a managed service for building GraphQL APIs. It is not used for controlling access to content distributed through Amazon CloudFront.
- D. JSON web token JWT. JWTs are a common mechanism for authentication and authorization in applications, they are not a native access control method for CloudFront. A custom solution would typically use a JWT to authorize a user and then generate a CloudFront signed URL or signed cookie as the final step.
- E. AWS Secrets Manager. This is an incorrect solution. AWS Secrets Manager is used to store secrets such as the private key needed to generate signed URLs or cookies on the server side. It is not part of the access control mechanism for the end user. Therefore, the correct solutions are A and

---

**39. A company is developing a microservices application that will provide a search catalog for customers. The company must use REST APIs to present the front end of the application to users. The REST APIs must access the back-end services that the company hosts in containers in private VPC subnets. Which solution will meet these requirements?**
- A. Design a websocket API by using Amazon API gateway. Host the application in Amazon Elastic Container Service Amazon ECS in a private subnet. create a private VPC link for API gateway to access Amazon ECS. This is an incorrect solution. The question explicitly states that the company must use REST APIs, not websocket APIs. ✅
- B. Elastic Container Service, Amazon ECS in ECS. This is the correct solution. It meets both requirements. It uses the specified REST API with API gateway to connect API gateway to the ECS services in the private subnet. It correctly uses a private VPC link which is the specific AWS feature designed to enable this private integration without exposing the backend services to the internet.
- C. Design a websocket API by using Amazon API gateway. Host the application in ECS in a private subnet. Create a security group for API gateway to access Amazon ECS. This is an incorrect solution for two reasons. First, it specifies a websocket API instead of a REST API. Second, a security group by itself is not sufficient to enable connectivity from API gateway to a private subnet. A network path via a VPC link is required.
- D. Design a REST API by using Amazon API gateway. Host the Create a security group for API gateway to access Amazon ECS. This is an incorrect solution. While it correctly specifies a REST API, it proposes using only a security group for access. A security group is a firewall, but it does not provide the necessary network route for the public API gateway service to reach the private resources in the VPC. A VPC link is required for this. ECS.

---

**40. A global marketing company has applications that run in the AP Southeast 2 region and the EU West one region. Applications that run in a VPC in US West 1 need to communicate securely with databases that run in a VPC in AP Southeast 2. Which network design will meet these requirements?**
- A. Create a VPC peering connection between the EU West one VPC and the AP Southeast 2 VPC. Create an inbound rule in the EU West one application security group that security group. This is an incorrect solution. The traffic flow is from the application to the database. Therefore, the inbound security group rule should be on the database security group in AP Southeast 2, not on the application security group in EU West one.
- B. Configure a VPC peering connection between the AP Southeast 2 VPC and the EU West 1 VPC. Update the subnet route tables. create an inbound rule in the AP southeast 2 database security group that is an incorrect solution. While the networking part is correct, it is not possible to reference a security group ID from a different AWS region in a security group rule. Security groups are a regional resource.
- C. Configure a VPC peering connection between the AP Southeast 2VPC and the EU West one VPC. Update the subnet route tables. Create an inbound rule in the AP Southeast 2 database security group that allows traffic from the EU West one application server IP addresses. ✅
- D. Create a transit gateway with a pairing attachment between the EU West one VPC and the AP Southeast 2 VPC. create an inbound rule in the database security group that references the security group ID of the application servers in EU West one. This is an incorrect solution. While using a transit gateway is a valid way to connect the VPCs, this option makes the same mistake as option B by trying to reference a security group ID from another region which is not supported. Therefore, the correct solution is

---

**41. A company has an application that collects data from IoT sensors on automobiles. The data is streamed and stored in Amazon S3 through Amazon Kinesis data fire hose. The data produces trillions of S3 objects each year. Each morning, the company uses the data from the previous 30 days to retrain a suite of machine learning ML models. For times each year, the company uses the data from the previous 12 months to perform analysis and train other ML models. The data must be available with minimal delay for up to one year. After one year, the data must be retained for archival purposes. Which storage solution meets these requirements most cost effectively?**
- A. S3 Intelligent-Tiering is not the most cost-effective choice for a workload with a predictable access pattern due to its monitoring costs.
- B. Use the S3 intelligent tiering storage class. Configure S3 Intelligent-Tiering to automatically move objects to S3 Glacier deep archive after one year. This is an incorrect solution for the same reason as option
- C. Use the S3 standard and frequent access S3 standard IIA storage class. Create an S3 life cycle policy to transition objects to S3 Glacier deep archive after one year. This is an incorrect solution. Data is accessed daily for the first 30 days. Placing new data directly into S3 standard IIA would result in high data retrieval fees for this initial period of frequent access making it more expensive than using S3 standard.
- D. Use the S3 standard storage class. Create an S3 life cycle policy to transition objects to S3 standard and frequent access. S3 standard IIA after 30 days and then to S3 Glacier deep archive after 1 year. ✅

---

**42. A company has an ordering application that stores customer information in Amazon RDS for MySQL. During regular business hours, employees run one-time queries for reporting purposes. Timeouts are occurring during order processing because the reporting queries are taking a long time to run. The company needs to eliminate the timeouts without preventing employees from performing queries. What should a solutions architect do to meet these requirements?**
- A. Create a read replica. Move reporting queries to the read replica. ✅
- B. Create a read replica. Distribute the ordering application to the primary DB instance and the read The ordering application performs write operations creating orders and a read replica by definition is read only. It is not possible to send right traffic from the application to a read replica.
- C. Migrate the ordering application to Amazon DynamoDB with ondemand capacity. from a relational database like MySQL to a NoSQL database like DynamoDB is a major architectural change that would require significant application rewrites. This is an overly complex solution when a much simpler native feature like read replicas can solve the problem.
- D. Schedule the reporting queries for non- peak hours. This is an incorrect solution. The question states that the solution must not prevent employees from performing queries. Scheduling the queries only for specific times directly contradicts this requirement by restricting when the employees can do their work. Therefore, the correct solution is a create a read replica. Move reporting queries to the read replica.

---

**43. A company recently launched a variety of new workloads on Amazon EC2 instances in its AWS account. The company needs to create a strategy to access and administer the instances remotely and securely. The company needs to implement a repeatable process that works with native AWS services and follows the AWS wellarchchitected framework. Which solution will meet these requirements with the least operational overhead?**
- A. Use the EC2 serial console to directly access the terminal interface of each instance for administration. This is an incorrect solution. The EC2 serial console is primarily a troubleshooting tool for situations where an instance is unreachable via the network. It is not intended for routine day-to-day administrative tasks and lacks the features of a full remote session.
- B. Attach the appropriate IM role to each existing establish a remote SSH session. ✅
- C. Create an administrative SSH key pair. Load the public key into each EC2 instance. Deploy a bastion host in a public subnet to provide a tunnel for administration of each instance. This is an incorrect solution. While this is a traditional and valid pattern, it incurs significant operational overhead. It requires managing and securing the bastion host itself as well as distributing and rotating SSH keys for all administrators. This is not the solution with the least overhead.
- D. Establish an AWS sightto-sightVPN connection. Instruct administrators to use their local on- premises machines to connect directly to the instances by using SSH keys across the VPN tunnel. This is an incorrect solution. This approach is designed for hybrid connectivity between a VPC and an on- premises network, not as a general purpose remote administration tool. It has high setup and maintenance overhead. Still relies on SSH key management and assumes administrators will always connect from the on- premises network. Therefore, the correct solution is

---

**44. A company is migrating an on premises application to AWS. The company wants to use Amazon Redshift as a solution. Which use cases are suitable for Amazon Redshift in this scenario?**
- A. Choose three.. supporting data APIs to access data with traditional containerized and event-driven applications. B supporting clientside and serverside encryption.
- C. Building analytics workloads during specified hours and when the application is not active. This is a correct use case. This describes a classic data warehousing pattern where data is loaded from operational systems often during off- peak hours and then analyzed. Redshift is specifically built for these types of large-scale analytics and business intelligence workloads. D caching data to reduce the pressure on the backend database. This is an incorrect use case. Redshift is a persistent data warehouse, not an in-memory cache. The appropriate AWS service for caching is Amazon Elasticache. E scaling globally to support pabytes of data and tens of millions of requests per minute. This is a correct use case. Amazon Redshift is designed for massive scalability. It can store pabytes of data and features like concurrency scaling allow it to handle thousands of concurrent queries to support a large number of users or high query volumes. F. creating a secondary management console. This is an incorrect use case. This phrasing describes features more typical of a transactional database like Amazon RDS, eg creating a read replica or a multi-AZ standby. Redshift achieves high availability and disaster recovery through different mechanisms such as its internal cluster fault tolerance and automated cross region snapshots not by creating a secondary replica in this manner. Therefore, the correct solutions are B, C, and E. ✅
- D. Caching data to reduce the pressure on the backend database.
- E. Scaling globally to support pabytes of data and tens of millions of requests per minute. F creating a secondary replica of the cluster by using the AWS management console. This question asks to identify the correct features and use cases for Amazon Redshift which is AWS managed data warehousing service. Let's Supporting data APIs to access data with event-driven applications. This is an incorrect use case. Amazon Redshift is a data warehouse designed for online analytical processing OLAP and is optimized for complex queries over large data sets. It is not designed to serve as a backend for low latency high throughput API calls from applications that is a use case for transactional databases like Amazon RDS or Amazon Dynamo DB. B supporting client side and server side encryption. This is a correct use case. Amazon Redshift provides comprehensive security features including serverside encryption SSE for data at rest using AWSKMS and support for SSL/TLS to encrypt data in transit. Customers can also implement clientside encryption before loading data. ✅

---

**45. A company hosts multiple production applications. One of the applications consists of resources from Amazon EC2, AWS Lambda, Amazon RDS, Amazon Simple Notification Service, Amazon SNS, and Amazon Simple Q Service, Amazon SQS. Across multiple AWS regions, all company resources are tagged with a tag name of application and a value that corresponds to each application. A solutions architect must provide the quickest solution for identifying all of the tagged components. Which solution meets these requirements?**
- A. use AWS CloudTrail to generate a list of resources with the application tag. This is an incorrect solution. AWS CloudTrail is a service that records API activity and events. While it can show which tags were applied when a resource was created, it is not a tool for querying the current state of all existing resources. Searching through event logs would be an extremely slow and inefficient way to compile this list.
- B. use the AWS CLI to query each service components. This is an incorrect solution. While this approach would eventually work, it would require writing a complex script that iterates through every region and then makes separate API calls for each individual service EC2, Lambda, RDS, etc. This would be slow to execute and requires significant development effort. So, it is not the quickest solution.
- C. Run a query in Amazon CloudWatch Logs Insights to report on the components with the application tag. This is an incorrect solution. Amazon CloudWatch Logs Insights is a tool for analyzing log data stored in CloudWatch logs. It does not have the capability to query the live configuration or tags of AWS resources like EC2 or RDS.
- D. Run a query with the AWS resource groups tag editor to report on the resources globally with the application tag. ✅

---

**46. A company is running a batch application on Amazon EC2 instances. The application consists of a backend with multiple Amazon RDS databases. The application is causing a high number of reads on the databases. A solutions architect must reduce the number of database reads while ensuring high availability. What should the solutions architect do to meet this requirement?**
- A. Add Amazon RDS read replicas. ✅
- B. Use Amazon Elastic for Reddus. This is an incorrect solution in this context. While elastic can be used to cache frequently access data and reduce database reads, it requires application level code changes to implement caching logic. For a batch application that may perform large, complex queries, a read replica is a more direct and often more effective solution for scaling the database's read capacity than implementing an in-memory cache.
- C. Use Amazon Route 53 DNS caching. This is an incorrect solution. Amazon Route 53 caches the results of DNS queries, resolving a domain name to an IP address. It does not cache the data from within a database and would have no effect on the number of red queries the application sends to the database.
- D. Use Amazon elastic cache for me. This is an incorrect solution. Similar to Reddus, Mem is an in-memory cache that can reduce database reads. However, it has fewer high availability features than elastic cache for Reddus. For example, it does not support multi-AZ replication. Furthermore, as with Reddus, a read replica is a more direct database level solution for this type of read scaling problem. Therefore, the correct solution is a add Amazon RDS read replicas. Thanks for watching. If you found this video interesting and helpful, please like, share and subscribe to our channel. See you in the next video.

---

**47. A company provides an API interface to customers so the customers can retrieve their financial information. The company expects a larger number of requests during peak usage times of the year. The company requires the API to respond consistently with low latency to ensure customer satisfaction. The company needs to provide a compute host for the API. Which solution will meet these requirements with the least operational overhead?**
- A. A use an application load balancer and Amazon Elastic Container Service Amazon ECS.
- B. Use Amazon API gateway and AWS Lambda functions with provision concurrency. ✅
- C. Use an elastic Kubernetes service Amazon EKS cluster. This is an incorrect solution. EKS is a powerful container orchestrator but has the highest operational overhead of all the options requiring management of the Kubernetes cluster nodes and associated resources.
- D. Use Amazon API reserved concurrency. This is an incorrect solution. This option is close but it confuses reserved concurrency with provisioned concurrency. Reserved concurrency is a feature that guarantees a maximum number of concurrent executions for a function protecting it from being throttled by other functions. However, it does not eliminate cold starts. To meet the consistently with low latency requirement, provision concurrency is the correct feature to use. Therefore, the correct solution is

---

**48. A solutions architect is creating a new VPC design. There are two public subnets for the load balancer, two private subnets for web servers, and two private subnets for MySQL. The web servers use only HTTPS. The solutions architect has already created a security group for the load balancer allowing port 443 from 0.0.0.0/ 0/0 company policy requires that each resource has the least access required to still be able to perform its tasks. Which additional configuration strategy should the solutions architect use to meet these requirements?**
- A. Create a security group for the web servers and allow port 443 from 0.0.0.0/ create a security group for the MySQL servers and allow port 3306 from the web server security group. B Create a network ACL for the web servers and allow port 443 from 0.0.0.0. Create a network ACL for the MySQL server security group.
- B. Create a network ACL for the web servers and allow port 443 from 0.0.0.0. incorrect solution for multiple reasons. First, security groups are a better tool for instance level security than network ACL. Second, the rule for the web servers is too permissive. Third, it is not possible for a network ACL rule to reference a security group as a source.
- C. from the web server security group. ✅
- D. Create a network ACL for the web servers and allow port 443 from the load balancer. Create a network ACL for is an incorrect solution. As with option B, it is not possible for a network ACL to reference a security group in its rules. Security groups are the appropriate tool for this type of reference-based access control. Therefore, the correct solution is

---

**49. A company wants to migrate an Oracle database to AWS. The database consists of a single table that contains millions of geographic information systems. GIS images that are high resolution and are identified by a geographic code when a natural disaster occurs. Tens of thousands of images get updated every few minutes. Each geographic code has a single image or row that is associated with it. The company wants a solution that is highly available and scalable during such events. Which solution meets these requirements most cost effectively?**
- A. Store the images and geographic codes in a database table. Use Oracle running on an Amazon RDS multi-AZDB instance.
- B. Store the images in Amazon S3 buckets. Use Amazon DynamoDB with the geographic code as the key and the image S3 URL as the value.
- C. Store the images and geographic codes in an Amazon DynamoDB table. Configure DynamoDB Accelerator DAX during times of high load.
- D. Store the images in Amazon S3 buckets. Store geographic codes and image S3 URLs in a database table. Use Oracle running on an Amazon RDS multi-AZDB instance. ✅

---

**50. An e-commerce company needs to run a scheduled daily job to aggregate and filter sales records for analytics. The company stores the sales records in an Amazon S3 bucket. Each object can be up to 10 GB in size. Based on the number of sales events, the job can take up to an hour to complete. The CPU and memory usage of the job are constant and are known in advance. A solution's architect needs to minimize the amount of operational effort that is needed for the job to run. Which solution meets these requirements?**
- A. Regardless of how it is invoked, the Lambda function is still limited to a 15-minute maximum execution time, which is not long enough for the 1-hour job.
- B. Create an AWS Lambda function. Create an Amazon API gateway HTTP API and integrate the API with the function. Create an Amazon EventBridge scheduled event that calls the API and invokes the function. This is an incorrect solution for the same reason as option
- C. Create an Amazon Elastic Container Service Amazon ECS cluster with an AWS Fargate launch type. Create an Amazon event bridge scheduled event that launches an ECS task on the cluster to run the job. This is the correct solution. Amazon ECS is designed to run containerized applications and can easily handle longunning tasks without a short timeout. The AWS Fargate launch type is serverless meaning AWS manages the underlying compute infrastructure. This completely eliminates the need to provision, patch or scale servers which directly meets the requirement to minimize operational effort. ✅
- D. Create an Amazon Elastic Container Service, Amazon ECS cluster with an Amazon EC2 launch type and an autoscaling group with at least one EC2 instance. Create to run the job. This is an incorrect solution. While using ECS with the EC2 launch type would work, it does not minimize operational effort. This approach requires the company to manage the cluster of EC2 instances including patching the operating system, managing instance scaling and handling security. The Fargate launch type is superior for minimizing operational overhead. Create an Amazon elastic container service Amazon ECS cluster with an AWS Fargate launch type. Create an Amazon event bridge scheduled event that launches an ECS task on the cluster to run the job.

---

**51. A solutions architect wants all new users to have specific complexity requirements and mandatory rotation periods for IM user passwords. What should the solutions architect do to accomplish this?**
- A. Set an overall password policy for the entire AWS account. ✅
- B. Set a password policy for each IM user in the AWS account. This is an incorrect solution. AWS IM does not have a feature to configure separate password policies for individual users. The password policy is a global setting for the entire account.
- C. Use thirdparty vendor This is an incorrect solution. While third party identity solutions can be used to manage users, it is not necessary for this requirement. AWS provides a native built-in feature to manage IM user password policies which is simpler and more direct.
- D. Attach an Amazon CloudWatch rule to the create newser event to set the password with the appropriate requirements. This is an incorrect solution. This describes a complex and technically infeasible process. A password policy is a set of rules that are enforced when a user sets or changes their password. It is not something that can be applied retroactively by an event after a user has been created. Therefore, the correct solution is a set an overall password policy for the entire AWS account.

---

**52. An e-commerce company is running a multi-tier application on AWS. The front end and backend tiers both run on Amazon EC2 and the database runs on Amazon RDS for MySQL. The backend tier communicates with the RDS instance. There are frequent calls to return identical data sets from the database that are causing performance slowdowns. Which action should be taken to improve the performance of the backend?**
- A. Implement Amazon SNS to store the database calls.
- B. Implement Amazon Elastic to cache the large data sets. ✅
- C. Implement an RDS for MySQL read replica to cache database calls.
- D. Implement Amazon Kinesis data fire hose to stream the calls to the database. This question describes a performance problem caused by a back-end application repeatedly fetching the same data from a database. This is a classic use case for a caching layer to reduce the load on the database and improve response times. Let's look at each option. A implement Amazon SNS to store the database calls. This is an incorrect solution. Amazon SNS is a pub/sub messaging service used for sending notifications and decoupling application components. It is not a caching service and cannot be used to store or retrieve database query results. B implement Amazon elastic to cache the large data sets. This is the correct solution. Amazon elastic is a managed inmemory caching service designed for this exact purpose. The application can store the results of frequent database queries in the elastic. Subsequent requests for the same data can be served instantly from the in-memory cache which is much faster than querying the database and significantly reduces the load on the RDS instance. C implement an RDS for MySQL read replica to cache database calls. This is an incorrect solution. An RDS read replica is a readonly copy of the database used to scale out read traffic, not to cache query results. While it would offload the read queries from the primary database, the replica would still have to execute the expensive query each time. for frequently requested identical data sets. An in-memory cache like elastic cache is a more efficient and higher performance solution. D implement Amazon Kinesis data fire hose to stream the calls to the database. This is an incorrect solution. Amazon Kinesis data fire hose is a service for loading streaming data into data warehouses and data lakes for analytics. It is an ingestion service and is not relevant to optimizing application database query performance. Therefore, the correct solution is

---

**53. A retail company has several businesses. The IT team for each business manages its own AWS account. Each team account is part of an organization in AWS organizations. Each team monitors its product inventory levels in an Amazon Dynamo DB table in the team's own AWS account. The company is deploying a central inventory reporting application into a shared AWS account. The application must be able to read items from all the teams DynamoDB tables. Which authentication option will meet these requirements most securely?**
- A. integrate DynamoDB with AWS Secrets Manager in the inventory application account. This is an incorrect solution. This approach would still require creating long-term IM user credentials in each business account and storing them in secrets manager. While using secrets manager is better than hard- coding keys. The most secure method avoids using long-term credentials altogether.
- B. In every business account, create an IM user that has programmatic access. This is an incorrect solution. This is the least secure approach as it involves creating and managing static long-term access keys. These keys are a significant security risk if they are ever leaked and require a manual rotation process which is prone to error.
- C. In every business application to use app underscore ro and assume the cross account role buo table. ✅
- D. Integrate DynamoDB with AWS Certificate Manager ACM. This is an incorrect solution. AWS certificate manager is used to manage SSL/TLS certificates for securing network traffic encryption in transit. It is not used for IM authentication or authorization to control access to AWS services like Dynamo DB. Therefore, the correct solution is

---

**54. A company needs to provide its employees with secure access to confidential and sensitive files. The company wants to ensure that the files can be accessed only by authorized users. The files must be downloaded securely to the employees devices. The files are stored in an on premises Windows file server. However, due to an increase in remote usage, the file server is running out of capacity. Which solution will meet these requirements?**
- A. Migrate the file server to an Amazon EC2 instance in a public subnet. Configure the security group to limit inbound traffic to the employees IP addresses. This is an incorrect solution. Placing a server with confidential files in a public subnet introduces a significant security risk. Furthermore, managing access by whitelisting individual employee IP addresses is not a scalable or reliable method for a remote workforce whose IP addresses change frequently.
- B. Migrate the files to an system with the on premises active directory. Configure AWS ClientVPN. ✅
- C. Migrate the files to Amazon S3 and create a private VPC endpoint. Create a signed URL to allow download. This is an incorrect solution. Amazon S3 is an object store, not a file system, and does not provide the same user experience as a Windows file server. eg mapped network drives using signed URLs is a programmatic access method and is not userfriendly for general file browsing. A private VPC endpoint does not on its own provide access for remote users.
- D. Migrate the files to Amazon S3 and create a public VPC endpoint. Allow employees to sign on with AWS IM identity center AWS single sign on. This is an incorrect solution. The term public VPC endpoint is not a valid AWS concept. Making confidential files publicly accessible in S3 would be a major security breach. S3 is also not a suitable replacement for a file server in this context. Therefore, the correct solution is

---

**55. A company needs to transfer 600 terabytes of data from its on- premises network attached storage NAS system to the AWS cloud. The data transfer must be complete within 2 weeks. The data is sensitive and must be encrypted in transit. The company's internet connection can support an upload speed of 100 megabits per second. Which solution meets these requirements?**
- A. use Amazon S3 multi-art upload functionality to transfer the files over HTTPS. This is an incorrect solution. While HTTPS provides the required intransit encryption, this method is still limited by the 100 megabits per second network bandwidth. It would take far longer than the twoe deadline to complete the transfer.
- B. Create a VPN connection between the on- premises NAS system and the nearest AWS region. transfer the data over the VPN connection. This is an incorrect solution. A VPN secures the data in transit but does not increase the available network bandwidth. The transfer would still be bottlenecked by the 100 megabits per second connection and would not meet the twoe requirement.
- C. Use the AWS Snow family console to order several AWS Snowball Edge storage optimized devices. Use the devices to transfer the data to Amazon S3. This is the correct solution. The AWS Snowball service is a physical data transport solution designed for this exact use case. It bypasses the slow network connection entirely. The company can order multiple Snowball devices, each holding up to 80 terabytes, load the data at high speed locally, and ship them to AWS for ingestion. This entire process can easily be completed within the twoe window. It is secure as data is encrypted on the devices and is the most cost-effective solution for a one-time transfer of this magnitude. ✅
- D. Set up a 10 Gbits per second AWS direct connect connection between the company location and the nearest AWS region. Transfer the data over a VPN connection into the region to store the data in Amazon S3. This is an incorrect solution. While a 10 Gbits per second connection would be fast enough, provisioning a new direct connect circuit typically takes weeks or months, which would not meet the twoe deadline. It is also a very expensive option for a one-time data transfer compared to using the Snowball service. Use the AWS Snow family console to order several AWS Snowball edge storage transfer the data to Amazon S3.

---

**56. A company deploys an application on five Amazon EC2 instances. An application load balancer ALB distributes traffic to the instances by using a target group. The average CPU usage on each of the instances is below 10% most of the time with occasional surges to 65%. A solutions architect needs to implement a solution to automate the scalability of the application. The solution must optimize the cost of the architecture and must ensure that the application has enough CPU resources when surges occur. Which Create an Amazon CloudWatch alarm that enters the alarm state when the CPU utilization metric is less than 20%.**
- A. Create an AWS Lambda function that the CloudWatch alarm invokes to terminate one of the EC2 instances in the ALB target group.
- B. Create an EC2 and the target value to 50%. Add the EC2 instances to the autoscaling group. ✅
- C. Create an EC2 ALB as the load balancer and the is an incorrect solution. This sets up an autoscaling group but fails to configure a scaling policy. Without a scaling policy, the group will only maintain the desired capacity of three instances and will not automatically scale in or out in response to changes in CPU load.
- D. Create two Amazon CloudWatch alarms. Configure the alarms to publish to an Amazon simple notification service. Amazon SNS topic to send an email message. After receiving the message, log in to decrease or increase the number of EC2 instances that are running. This is an incorrect solution. This solution is not automated. It relies on a human operator to receive an email and manually scale the instances. This is slow, prone to error, and does not meet the requirement to automate scalability. Therefore, the correct solution is

---

**57. A company is implementing a shared storage solution for a media application that is hosted in the AWS cloud. The company needs the ability to use SMB clients to access data. The solution must be fully managed. Which AWS solution meets these requirements?**
- A. Create an AWS storage gateway volume gateway. Create a file share that uses the required client protocol. Connect the application server to the file share.
- B. Create an AWS storage gateway tape gateway. Configure tapes to use Amazon S3. Connect the application server to the tape gateway. This is an incorrect solution. A tape gateway is a virtual tape library VTL used for backup and archival purposes. It is not an active shared file storage system for applications.
- C. Create an Amazon EC2 Windows instance. Install and configure a Windows fileshare role on the instance. Connect the application server to the fileshare. This is an incorrect solution. While this would provide an SMB file share, it is not a fully managed solution. With this approach, the company would be responsible for managing the EC2 instance, including patching, backups, and ensuring high availability.
- D. Create an Amazon FSX for Windows file server file system. Attach the file system to the origin server. Connect the application server to the file system. This is the correct solution. Amazon FSX for Windows file server is a fully managed service that provides a native Windows file system. It supports the SMB protocol is designed for shared access and AWS handles all the management of the underlying infrastructure. This service perfectly meets all the stated requirements. Create an Amazon FSX for Windows file server file system. Attach the file system to the origin server. Connect the application server to the file system. ✅

---

**58. An application runs on an Amazon EC2 instance in a VPC. The application processes logs that are stored in an Amazon S3 bucket. The EC2 instance needs to access the S3 bucket without connectivity to the internet. Which solution will provide private network connectivity to Amazon S3?**
- A. Create a gateway VPC endpoint to the S3 bucket. This is the correct solution. A gateway VPC endpoint is a specific AWS networking component designed to provide a private secure connection between a VPC and Amazon S3 and Dynamo DB. Traffic from the EC2 instance to S3 is routed through the endpoint over the private AWS network completely avoiding the need for an internet gateway or NAT gateway. This is the purpose-built solution for this requirement. ✅
- B. Stream the logs to Amazon CloudWatch logs. Export the logs to the S3 bucket. This is an incorrect solution. This describes a different data ingestion path into S3. It does not solve the problem of how the EC2 instance can access the S3 bucket to process the logs that are already there.
- C. Create an instance profile on Amazon EC2 to allow S3 access. This is an incorrect solution. An instance profile with an IM RO is used to grant the EC2 instance permissions authorization to access S3. However, it does not provide the required network connectivity. The instance still needs a network path to S3 which a VPC endpoint provides privately.
- D. Create an Amazon API gateway API with a private link to access the S3 endpoint. This is an incorrect solution. This is an overly complex architecture that is not suited for this simple requirement. It suggests building a custom API in front of S3 which is unnecessary when a direct private networking feature like a VPC endpoint exists. Therefore, the correct solution is a create a gateway VPC endpoint to the S3 bucket.

---

**59. A meteorological startup company has a custom web application to sell weather data to its users online. The company uses Amazon DynamoDB to store its data and wants to build a new service that sends an alert to the managers of four internal teams every time a new weather event is recorded. The company does not want this new service to affect the performance of the current application. What should a solutions architect do to meet these requirements with the least amount of operational overhead?**
- A. Use DynamoDB transactions to write new event data to the table. Configure the transactions to notify internal teams.
- B. Have the current application publish a message to four Amazon SNS topics have each team subscribe to one topic. This is an incorrect solution. Modifying the application to make multiple synchronous API calls to SNS would add latency to the application's core write path. This would directly affect the performance of the current application which violates a key requirement.
- C. Enable Amazon DynamoDB streams on the table. Use triggers to write to a single Amazon simple notification service. Amazon SNS topic to which the teams can subscribe. This is the correct solution. This is a classic event-driven architecture that completely decouples the notification logic from the main application. Enabling DynamoDB streams captures all data modifications asynchronously with minimal impact on table performance. A trigger, typically an AWS Lambda function, can then process these stream events and publish a message to a single SNS topic. All interested teams can subscribe to this topic. This solution is fully managed, serverless, and has the least operational overhead. ✅
- D. Add a custom attribute to each record to flag new items. Write a cron job that scans the table every minute for items that are new and notifies an Amazon simple Q service Amazon SQS cue to which the teams can subscribe. This is an incorrect solution. Continuously scanning a DynamoDB table is inefficient, expensive in terms of read capacity consumption and can negatively impact the performance of the main application. This polling based approach also has higher operational overhead and is not as realtime as the streambased approach. Enable Amazon DynamoDB streams on the Amazon simple notification service Amazon SNS. Topic to which the teams can subscribe.

---

**60. A company has migrated an application to Amazon EC2 Linux instances. One of these EC2 instances runs several 1-hour tasks on a schedule. These tasks were written by different teams and have no common programming language. The company is concerned about performance and scalability while these tasks run on a single instance. A solution's architect needs to implement a solution to resolve these concerns. Which solution will meet these requirements with the least operational overhead?**
- A. Use AWS batch to run the tasks as jobs. Schedule the jobs by using Amazon Event Bridge, Amazon CloudWatch events. ✅
- B. Convert the EC2 instance to a container. Use AWS AppRunner to create the container on demand to run the tasks as jobs. This is an incorrect solution. AWS AppRunner is a managed service for deploying and running containerized web applications and APIs that respond to HTTP requests. It is not designed for running scheduled non-interactive batch jobs.
- C. Copy the tasks into AWS Lambda functions. Schedule the Lambda functions by using Amazon Event Bridge Amazon CloudWatch events. This is an incorrect solution. The maximum execution time for an AWS Lambda function is 15 minutes since the tasks can run for up to 1 hour. Lambda is not a suitable service for this workload.
- D. Create an Amazon machine image AMI of the EC2 instance that runs the tasks. Create an autoscaling group with the AMI to run multiple copies of the instance. This is an incorrect solution. While this could be made to work, it would have high operational overhead. It would require manually building a job queuing and dispatching system for example using Amazon SQS and managing the scaling of the autoscaling group. This is essentially rebuilding the functionality that AWS batch provides as a managed service thus failing the least operational overhead requirement. Therefore, the correct solution is a use AWS batch to run the tasks as jobs. Bridge, Amazon CloudWatch events.

---

**61. A gaming company uses Amazon Dynamo DB to store user information such as geographic location, player data, and leaderboards. The company needs to configure continuous backups to an Amazon S3 bucket with a minimal amount of coding. The backups must not affect availability of the application and must not affect the read capacity units RCUs that are defined for the table. Which solution meets these requirements?**
- A. Use an Amazon EMR cluster. Create an Apache Hive job to back up the data to Amazon S3.
- B. Export the data directly from DynamoDB to Amazon S3 with continuous backups. Turn on point in time recovery for the table. ✅
- C. Configure Amazon DynamoDB streams. Create an AWS Lambda function to consume the stream and export the data to an Amazon S3 bucket. This is an incorrect solution. This describes a change data capture CDC architecture, not a true backup solution. It would require custom code in a lambda function to process the stream and would be complex to manage for creating consistent point in-time backups of the entire table.
- D. Create an AWS Lambda function to export the data from the database tables to Amazon S3 on a regular basis. Turn on point in time recovery for the table. This is an incorrect solution. A custom lambda function performing this export would have to execute a scan operation on the table to read all the items. A scan operation consumes a large amount of RCUs which directly violates the requirement that the backup process must not affect the table's read capacity. Therefore, the correct solution is

---

**62. A company needs guaranteed Amazon EC2 capacity in three specific availability zones in a specific AWS region for an upcoming event that will last one week. What should the company do to guarantee the EC2 capacity?**
- A. Purchase reserved instances that specify the region needed. ✅
- B. Create an ondemand region needed. This is an incorrect solution. On demand capacity reservations are created for a specific availability zone, not for an entire region. The requirement is for capacity in three specific availability zones. So this option is not specific enough.
- C. the region and three availability zones needed. This is an incorrect solution. While purchasing zonal reserved instances does provide a capacity guarantee in the specified availability zones, it requires a long-term commitment of 1 or 3 years. This is not a cost-effective or practical solution for an event that lasts only one week.
- D. Create an ondemand capacity reservation that specifies the region and three availability zones needed. This is the correct solution. On demand capacity reservations are the specific AWS service design to reserve capacity for any duration without a long-term commitment. To meet the requirement, the company would create a separate capacity reservation in each of the three specified availability zones. This guarantees the capacity will be available for the oneweek event and the reservations can be cancelled afterward. availability zones needed.

---

**63. A company has an AWS account used for software engineering. The AWS account has access to the company's on premises data center through a pair of AWS Direct Connect connections. All nonVPC traffic routes to the virtual private gateway. A development team recently created an AWS Lambda function through the console. The development team needs to allow the function to access a database that runs in a private subnet in the company's data center. Which solution will meet these requirements?**
- A. Configure the Lambda function to run in the VPC with the appropriate security group. This is the correct solution. By configuring the Lambda function to run within the customer's VPC, it is assigned a network interface and a private IP address from the VPC's subnets. This gives the function a network presence inside the VPC, allowing it to use the VPC's routing rules, which are already configured to send traffic to the on- premises data center through the virtual private gateway and the direct connect connection. ✅
- B. Set up a VPN connection from AWS to the data center. Route the traffic from the Lambda function through the VPN. This is an incorrect solution. The company already has a high performance private connection via AWS Direct Connect. Creating a separate VPN connection is redundant and unnecessary. The problem is not the lack of connectivity between the VPC and the data center, but the Lambda functions access to that existing connection.
- C. connect. This is an incorrect solution. The question implies the VPC route tables are already correctly configured to route traffic to the on- premises network. The problem is that the Lambda function by default is not inside the VPC and is therefore not subject to the VPC's route tables. The function must first be placed in the VPC before the route tables can affect its traffic.
- D. Create an elastic IP address. Configure the lambda function to send traffic through the elastic IP address without an elastic network interface. This is an incorrect solution. An elastic IP address provides a static public IP for internetf facing traffic. It is not used for private connectivity to an on- premises data center. Furthermore, the concept of using an elastic IP without a network interface is not valid. Therefore, the correct solution is a configure the lambda function to run in the VPC with the appropriate security group.

---

**64. A solutions architect needs to securely store a database username and password that an application uses to access an Amazon RDSDB instance. The application that accesses the database runs on an Amazon EC2 instance. The solutions architect wants to create a secure parameter in AWS systems manager parameter store. What should the solutions architect do to meet this requirement?**
- A. Create an IM role that has read access to the EC2 instance. This is the correct solution to retrieve a secure encrypted parameter. The EC2 instance needs two permissions. Permission to read the parameter from parameter store SSM get parameter and permission to decrypt the parameters value using the appropriate KMS key. KMS decrypt. The standard and most secure way to grant these permissions to an EC2 instance is by attaching an IM role via an instance profile that contains these permissions. ✅
- B. Create an IM policy that allows read access to the parameter store parameter. Assign this IM policy to the EC2 instance. This is an incorrect solution. You cannot attach an IM policy directly to an EC2 instance. Policies are attached to IM identities like users, groups or roles. The correct procedure is to attach the policy to a role and then assign the role to the instance.
- C. Create an IM trust relationship between the parameter store parameter and the EC2 instance. Specify Amazon RDS as a principle in the trust policy. This is an incorrect solution. IM trust relationships are defined on IM roles to specify which principles like an EC2 service can assume that role. They are not created between AWS resources like a parameter and an EC2 instance.
- D. Create an IM trust relationship between the DB instance and the EC2 instance. Specify systems manager as a principle in the trust policy. This is an incorrect solution. This option also misunderstands how IM trust relationships work. They are not defined between resources like DB and EC2 instances. Therefore, the correct solution is a create an IM role that has read access to the parameter store parameter. Allow decrypt access to an AWS key management service. AWS KMS key that is used to encrypt the parameter. Assign this IM RO to the EC2 instance.

---

**65. A developer has an application that uses an AWS Lambda function to upload files to Amazon S3 and needs the required permissions to perform the task. The developer already has an IM user with valid IM credentials required for Amazon S3. What should a solutions architect do to grant the permissions?**
- A. Add required IM permissions in the resource policy of the Lambda function. This is an incorrect solution. A Lambda function is granted permissions through an IM execution role. An identity based policy, not a resource policy. Resource policies are attached to resources like S3 buckets or SNS topics to define who can access them.
- B. It relies on embedding long-term user credentials in the code which is not a secure practice.
- C. Create a new IM user and use the existing IM credentials in the Lambda function. This is an incorrect solution for the same reason as option
- D. Create an IM execution role with the required permissions and attach the IM role to the Lambda function. ✅

---
