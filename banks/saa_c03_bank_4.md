# SAA-C03 Real Exam Bank 4 (Q196-Q260)

**1. A company has a stateless web application that runs on AWS Lambda functions that are invoked by Amazon API gateway. The company wants to deploy the application across multiple AWS regions to provide regional failover capabilities. What should a solutions architect do to route traffic to multiple regions?**
- A. Create Amazon Route 53 health checks for each region. Use an active active failover configuration. ✅
- B. Create an Amazon CloudFront distribution with an origin for each region. Use traffic. This is an incorrect solution. While CloudFront has an origin failover feature, it is designed to fail over between a primary and secondary origin for a single distribution. It is not the primary tool for routing enduser DNS requests across completely separate independent regional application stacks. Route 53 is the more appropriate service for DNS level regional traffic management.
- C. Create a transit gateway. requests. This is an incorrect solution. A transit gateway is a networking service for routing private traffic between VPCs and on premises networks. It is not used to route public internet traffic to public endpoints like API gateway.
- D. Create an application load is an incorrect solution. An application load balancer is a regional service. It cannot be deployed across multiple regions and cannot serve as a global entry point for regional failover. If the region where the ALB is deployed fails, the entire application would be unavailable. Therefore, the correct solution is

---

**2. A company is developing an e-commerce application that will consist of a load balanced front end, a containerbased application, and a relational database. A solutions architect needs to create a highly available solution that operates with as little manual intervention as possible. Which solutions meet these requirements?**
- A. Choose two. A create an Amazon RDSDB instance in multi-AZ mode. B create an Amazon RDSDB instance and one or more replicas in another availability zone. ✅
- B. Create an This is an incorrect solution. This describes read replicas which are primarily for read scaling. While a red replica can be manually promoted in a disaster, the process is not automatic and uses asynchronous replication which can lead to data loss. Multi-AZ is the correct choice for automated failover.
- C. Create an Amazon EC2 instance-based application load. This is an incorrect solution. A self-managed Docker cluster on EC2 requires a significant amount of manual intervention for setup, scaling, patching, and management, which contradicts a key requirement.
- D. Create an Amazon Elastic Container Service Amazon ECS cluster with a Fargate launch type to handle the dynamic application load. This is a correct solution for the container tier. Amazon ECS is a managed container orchestrator that can run applications in a highly available fashion across multiple availability zones. The AWS Fargate launch type is serverless, meaning AWS manages all the underlying server infrastructure. This provides the highest level of automation and requires the least amount of manual intervention. ✅
- E. create an Amazon elastic container service Amazon ECS cluster with an Amazon EC2 launch type to handle the dynamic application load. This is an incorrect solution. While ECS with the EC2 launch type is a valid option, it requires more manual intervention than the Fargate launch type because the user is responsible for managing the underlying cluster of EC2 instances. Fargate is the better choice for minimizing manual effort. Therefore, the correct solutions are A and D.

---

**3. A company recently migrated its web application to AWS by rehosting the application on Amazon EC2 instances in a single AWS region. The company wants to redesign its application architecture to be highly available and fault tolerant. Traffic must reach all running EC2 instances randomly. Which combination of steps should the company take to meet these requirements? Choose two.**
- A. Create an Amazon Route 53 failover routing policy. B create an Amazon Route 53 weighted routing policy. ✅
- B. Create an Amazon Route 53 weighted routing policy. This is an incorrect choice. A weighted routing policy distributes traffic based on specified proportions. Weights. While it can be used for load balancing, it is not specifically designed for the random distribution described. The multialue answer policy is a better fit.
- C. Create an Amazon Route 53 multivalue answer routing policy. This is a correct solution for the routing. A multialue answer policy allows route 53 to respond to DNS queries with up to eight records for healthy endpoints. The client then randomly chooses one of the returned IP addresses. This provides random clientside load balancing and when combined with health checks ensures that traffic is only sent to healthy solutions are C and E.
- D. Launch three EC2 instances, two instances in one availability zone and one instance in another availability zone.
- E. launch four EC2 instances, two instances in one availability zone and two instances in another availability zone. This question asks for a combination of an infrastructure layout and a DNS routing strategy to achieve high availability and random traffic distribution for a web application. Let's analyze the options starting with the infrastructure layout D and E and then the routing policy A, B, and

---

**4. A company wants to use artificial intelligence AI to determine the quality of its customer service calls. The company currently manages calls in four different languages, including English. The company will offer new languages in the future. The company does not have the resources to regularly maintain machine learning ML models. The company needs to create written sentiment analysis reports from the customer service call recordings. The customer service call recording text must be translated into English. Which combination of steps will meet these requirements?**
- A. Choose three.. Use Amazon Comprehend to translate the audio recordings into English.
- B. Use Amazon Lex to create the written sentiment analysis reports. This is an incorrect solution. Amazon Lex is a service for building conversational interfaces. Chat bots. It is not used for performing sentiment analysis on blocks of text.
- C. Use recordings into text. This is an incorrect solution. Amazon Poly performs the opposite function. It converts text into speech, not speech into text. The correct service for speech to text is Amazon transcribe.
- D. Use Amazon recordings in any language into text. This is a correct solution. Amazon transcribe is the fully managed AWS service that uses machine learning to convert speech into text. It supports multiple languages which meets the requirement. This is the first step in the pipeline. E use Amazon translate to translate text in any language to English. This is a correct solution. After the audio is converted to text by transcribe. Amazon translate can be used to translate the text from any of the source languages into English. This is the second step in the pipeline. F. Use Amazon Comprehend to create the sentiment analysis reports. This is a correct solution. Once the text is in English, Amazon comprehends built-in sentiment analysis feature can be used to determine the sentiment, positive, negative, neutral, or mixed. This is the final step in the required workflow. Therefore, the correct solutions are D, E, and F. ✅
- E. Use Amazon translate to translate text in any language to English. F. Use Amazon comprehend to create the sentiment analysis reports. This question asks for a combination of managed AWS AI services to build a pipeline that analyzes audio recordings. The required workflow is first convert the audio to text. Second, translate the text to English. And third, perform sentiment analysis on the English text. The solution must not require the company to manage ML models. Let's look at each option. audio recordings into English. This is an incorrect solution. Amazon Comprehend is a natural language processing service for text analysis, not for translation. The correct service for translation is Amazon translate. ✅

---

**5. A company's web application consists of an Amazon API gateway API in front of an AWS Lambda function and an Amazon DynamoDB database. The Lambda function handles the business logic and the DynamoDB table hosts the data. The application uses Amazon Cognto user pools to identify the individual users of the application. A solution's architect needs to update the application so that only users who have a subscription can access premium content. Which solution will meet this requirement with the least operational overhead?**
- A. Enable API caching and throttling on the API gateway API. This is an incorrect solution. API caching and throttling are features used for performance optimization and usage control respectively. They do not provide a mechanism to authorize or deny access to specific API methods based on a user's subscription level.
- B. Set up AWS WAF filter users who have a subscription. This is an incorrect solution. AWSW AAF is a web application firewall designed to protect against common web exploits. While it can filter requests based on headers or other parameters, it is not the appropriate tool for managing application level entitlements like subscription plans. This would be a complex and unconventional use of WAF.
- C. Apply fine- grained IM permissions to the premium content in the DynamoDB table. This is an incorrect solution. While fine- grained access control in Dynamo DB is possible, managing permissions at the database level for each user or subscription tier would be extremely complex and would not scale well. This approach has high operational overhead and enforces the check at the wrong layer of the application. It's more efficient to block unauthorized requests at the API gateway.
- D. implement API usage plans and API keys to limit the access of users who do not have a subscription. This is the correct solution. API gateway usage plans and API keys are the features designed for this exact purpose. The architect can create different usage plans, eg basic and premium and associate specific API methods with each plan. Subscribed users are issued an API key associated with the premium plan granting them access to the premium content. This is a configurationbased solution with an API gateway requires no code changes and has the least operational overhead. Implement API usage plans and API keys have a subscription. ✅

---

**6. A company has a web application that is based on Java and PHP. The company plans to move the application from on premises to AWS. The company needs the ability to test new site features frequently. The company also needs a highly available and managed solution that requires minimum operational overhead. Which**
- A. Create an Amazon S3 bucket. Enable static web hosting on the S3 bucket. Upload the static content to the S3 bucket. Use AWS Lambda to process all dynamic content.
- B. Deploy the web environments for feature testing. Thanks for watching. If you found this video interesting and helpful, please like, share, and subscribe to our channel. See you in the next video. Happy learning. ✅
- C. Deploy the web application to Amazon EC2 instances that are configured with Java and PHP. Use autoscaling groups and an application load balancer to manage the website's availability. This is an incorrect solution. While this infrastructure as a service is approach can be made highly available, it involves significantly more operational overhead than elastic beantock. The company would be responsible for configuring the instances, runtimes, load balancer, and scaling policies manually.
- D. Containerize the web application. Deploy the web application to Amazon EC2 instances. use the AWS load balancer controller to dynamically route traffic between containers that contain the new site features for testing. This is an incorrect solution. This approach requires the extra step of containerizing the application and involves more operational overhead than the managed pass solution offered by elastic beantock. Therefore, the correct solution is

---

**7. A company needs to export its database once a day to Amazon S3 for other teams to access. The exported object size varies between 2 GB and 5 GB. The S3 access pattern for the data is variable and changes rapidly. The data must be immediately available and must remain accessible for up to 3 months. The company needs the most cost-effective solution that will not increase retrieval time. Which S3 storage class should the company use to meet these requirements?**
- A. S3 Intelligent Tiering. ✅
- B. S3 Glacier Instant Retrieval. This is an incorrect solution. This storage class is designed for long-term, rarely accessed data. While it provides instant retrieval, it has a high per GB data retrieval fee. If the variable access pattern causes the data to be accessed frequently, the retrieval costs would become very high, making it not cost-effective.
- C. S3 Standard. This is an incorrect solution. S3 Standard is designed for frequently accessed data and has the highest storage cost. Since the access pattern is variable, much of the data will likely become infrequently accessed over time. Storing all of it in S3 Standard for 3 months would not be the most cost-effective option.
- D. Standard IA. This is an incorrect solution. S3 Standard IA has a lower storage cost but charges a fee for data retrieval. This is a risk for a variable access pattern. If the data is accessed more frequently than expected, the retrieval fees can quickly eliminate any storage cost savings. S3 Intelligent Tiering is a better choice as it manages this trade-off automatically. Therefore, the correct solution is

---

**8. A company's security team requests that network traffic be captured in VPC flow logs. The logs will be frequently accessed for 90 days and then accessed intermittently. What should a solutions architect do to meet these requirements when configuring the logs?**
- A. expiration of 90 days. This is an incorrect solution. Setting an expiration policy of 90 days would cause the logs to be permanently deleted after that period. The requirement is to retain the logs for intermittent access after 90 days, not to delete them.
- B. retain the logs for 90 days. This is an incorrect solution. VPC flow logs cannot be published directly to Amazon Kinesis data streams. The valid destinations are Amazon CloudWatch logs and Amazon S3.
- C. Intelligent Tiering. This is an incorrect solution. AWS CloudTrail is a service for logging API calls, not for capturing network traffic data. VPC flow logs cannot be sent to CloudTrail as a target.
- D. S3 Standard IA after 90 days. ✅

---

**9. A company needs to store contract documents. A contract lasts for 5 years. During the 5-year period, the company must ensure that the documents cannot be overwritten or deleted. The company needs to encrypt the documents at rest and rotate the encryption keys automatically every year. Which combination of steps should a solutions architect take to meet these requirements with the least operational overhead? Choose two.**
- A. object lock in governance mode. This is an incorrect solution. In governance mode, users with special IAM permissions can override or remove the lock settings. This does not meet the strict requirement that the documents cannot be deleted.
- B. object lock in compliance mode. This is a correct solution. Compliance mode ensures that a locked object version cannot be overwritten or deleted by any user, including the root user, until its retention period expires. This meets the strict immutability requirement. Encryption and key rotation, options C, D, and ✅
- C. Configure key rotation. This is an incorrect solution. With SSE-S3, AWS manages the encryption keys and their rotation, but the user has no control over the rotation schedule. It is not possible to configure a specific annual rotation period.
- D. rotation. This is a correct solution. When using customer-managed keys in KMS, you have the option to enable automatic annual key rotation with a single setting. AWS then handles the rotation process automatically. This meets the requirement for automatic annual rotation with the least operational overhead. ✅
- E. Use server-side encryption with AWS Key Management Service. AWS KMS. Customer-provided imported keys. Configure key rotation. This is an incorrect solution. When you import your own key material into KMS, automatic key rotation is not supported. You are responsible for manually rotating the keys, which results in high operational overhead. Therefore, the correct solutions are B and D.

---

**10. A company is using a content management system that runs on a single Amazon EC2 instance. The EC2 instance contains both the web server and the database software. The company must make its website platform highly available and must enable the website to scale to meet user demand. What should a solutions architect recommend to meet these requirements?**
- A. Move the database to Amazon RDS and enable automatic backups. Manually launch another EC2 instance in the same availability zone. Configure an application load balancer in the availability zone and set the two instances as targets.
- B. availability zone. Manually launch another EC2 instance in the same availability zone. This is an incorrect solution. This architecture places all components in a single availability zone, which is the opposite of a highly available design. It also relies on manual instance management, which does not provide scalability.
- C. two availability zones. ✅
- D. instance. This is an incorrect solution. While the web tier architecture is correct, this option proposes moving the database to another self-managed EC2 instance. This is not a highly available database solution and incurs significant operational overhead for management, patching, and backups compared to a managed service like Amazon Aurora or Amazon RDS. Therefore, the correct solution is

---

**11. A company has a mobile chat application with a data store based in Amazon DynamoDB. Users would like new messages to be read with as little latency as possible. A solutions architect needs to design an optimal solution that requires minimal application changes. Which method should the solutions architect select?**
- A. the code to use the DAX endpoint. ✅
- B. endpoint for the read replicas. This is an incorrect solution. The feature described here is Amazon DynamoDB global tables, which are used for multi-region deployments to provide low-latency reads to a global user base. While effective for its purpose, it does not provide the same level of microsecond in-memory caching performance as DAX for an in-region application.
- C. endpoint. This is an incorrect solution. Increasing the read capacity units, RCUs, allows the table to handle more read requests per second, throughput, and prevents throttling. However, it does not reduce the fundamental latency of a single read request, which is typically in the single-digit millisecond range. DAX is required to achieve microsecond latency.
- D. is an incorrect solution. While ElastiCache can provide low-latency caching, it is not API compatible with DynamoDB. This would require significant application code changes to implement caching logic, e.g., check the cache, handle cache misses by reading from DynamoDB, and write data back to the cache. This violates the minimal application changes requirement. Therefore, the correct solution is

---

**12. A company is developing a new mobile app. The company must implement proper traffic filtering to protect its application load balancer, ALB, against common application level attacks, such as cross-site scripting or SQL injection. The company has minimal infrastructure and operational staff. The company needs to reduce its share of the responsibility in managing, updating, and securing servers for its AWS environment.**
- A. them with the ALB. ✅
- B. with public hosting enabled. This is an incorrect solution. Amazon S3 is used for static web hosting. This does not address the requirement of protecting an existing application load balancer, which is used for dynamic applications.
- C. ALB as a protected resource. This is an incorrect solution. AWS Shield is a managed service that protects against distributed denial of service, DDoS, attacks, which are typically network and transport layer, layer three and four, attacks. It does not provide protection against application layer attacks like SQL injection or XSS. That is the function of AWS WAF.
- D. the traffic to the current ALB. This is an incorrect solution. This approach would require the company to manage the EC2 instance, the third-party firewall software, and its availability and scaling. This creates significant operational overhead and contradicts the requirement to reduce management responsibility. Therefore, the correct solution is

---

**13. A university research laboratory needs to migrate 30 terabytes of data from an on-premises Windows file server to Amazon FSx for Windows file server. The laboratory has a 1 gigabit per second network link that many other departments in the university share. The laboratory wants to implement a data migration service that will maximize the performance of the data transfer. However, the laboratory needs to be able to control the amount of bandwidth that the service uses to minimize the impact on other departments. The data migration must take place within the next 5 days.**
- A. Which AWS solution will meet these AWS Snowball.
- B. Amazon FSx File Gateway. This is an incorrect solution. An FSx File Gateway is a hybrid cloud storage solution that provides on-premises access to an Amazon FSx file system in the cloud. It is not a tool designed for a one-time bulk data migration from an existing file server. AWS DataSync. This is the correct solution. AWS DataSync is a fully managed data transfer service designed to accelerate and automate moving data between on-premises systems and AWS storage services, including Amazon FSx for Windows file server. It uses a custom protocol to maximize transfer performance and, crucially, includes a built-in bandwidth throttling feature. This allows the laboratory to control the amount of network bandwidth used, meeting all the requirements of the question.
- C. AWS DataSync. ✅
- D. AWS Transfer Family. This is an incorrect solution. AWS Transfer Family is a service for file transfers using protocols like SFTP, FTPS, and FTP. However, it supports Amazon S3 and Amazon EFS as storage backends, not Amazon FSx for Windows file server. Therefore, the correct AWS DataSync.

---

**14. A company runs a web application on Amazon EC2 instances in multiple availability zones. The EC2 instances are in private subnets. A solutions architect implements an internet-facing application load balancer, ALB, and specifies the EC2 instances as the target group. However, the internet traffic is not reaching the EC2 instances. How should the solutions architect reconfigure the architecture to resolve this issue?**
- A. Replace the ALB with a network load balancer. Configure a NAT gateway in a public subnet to allow internet traffic.
- B. 
- C. This is an incorrect solution. This action effectively turns the private subnets into public subnets, which has the same security flaw as option
- D. route to the private subnets. ✅

---

**15. A company hosts a multi-tier web application that uses an Amazon Aurora MySQL DB cluster for storage. The application tier is hosted on Amazon EC2 instances. The company's IT security guidelines mandate that the database credentials be encrypted and rotated every 14 days. What should a solutions architect do to meet this requirement with the least operational effort?**
- A. Create a new AWS Key Management Service, AWS KMS, encryption key. Use AWS Secrets Manager to create a new secret that uses the KMS key with the appropriate credentials. Associate the secret with the Aurora DB cluster. Configure a custom rotation period of 14 days. ✅
- B. Create two parameters in AWS Systems Manager Parameter Store. One for the username as a string parameter, and one that uses the secure string type for the password. Select AWS Key Management Service, AWS KMS, encryption for the password parameter, and load these parameters in the application tier. Implement an AWS Lambda function that rotates the password every 14 days.
- C. Store a file that contains the credentials in an AWS Key Management Service AWS KMS encrypted Amazon Elastic File System Amazon EFS file system mount the EFS file system in all EC2 instances of the application tier restrict the access to the file on the file system so that the application can read the file and that only superusers can modify the file. Implement an AWS Lambda function that rotates the key in Aurora every 14 days and writes new credentials into the file. D store a file that contains the credentials in an AWS Key Management Service AWS KMS encrypted Amazon S3 bucket that the application uses to load the credentials. Download the file to the application regularly to ensure that the correct credentials are used. Implement an AWS Lambda function that rotates the Aurora credentials every 14 days and uploads these credentials to the file in the S3 bucket. This question asks for the most efficient solution to securely store and automatically rotate database credentials for Amazon Aurora with the primary goal of minimizing operational effort. Let's look at each option. A create a new AWS Key Management Service AWS KMS encryption key. Use AWS Secrets custom rotation period of 14 days. This is the correct solution. AWS Secrets Manager is a fully managed service designed for this exact purpose. It securely stores credentials encrypted with KMS. Crucially, it has a built-in automated rotation feature for supported services like Amazon Aurora. You can simply configure the rotation schedule e.g. 14 days and Secrets Manager handles the entire rotation process. This is the solution with the least operational effort. B create two parameters in AWS Systems Manager parameter store. Implement an AWS Lambda function that rotates the password every 14 days. This is an incorrect solution. While parameter store can securely store the credentials, it does not have the native managed rotation capability that Secrets Manager has. This option would require the company to write deploy and maintain a custom Lambda function to handle the rotation logic which is a significant operational effort compared to the built-in feature in Secrets Manager. C store a file that contains the Amazon EFS file system. Implement an AWS Lambda function that rotates the key. This is an incorrect solution. Using a file on EFS is an overly complex and unconventional method for managing secrets. Like option B, it requires a custom-built Lambda function for rotation which results in high operational overhead. D store a file Key Management Service encrypted Amazon S3 bucket. Implement an Aurora credentials. This is an incorrect solution. Similar to the other incorrect options, this approach relies on a custom Lambda function to perform the rotation which is not the solution with the least operational effort. Using a file in S3 for credentials also introduces more complexity than using a dedicated secrets management service. Therefore, the correct solution is A custom rotation period of 14 days.

---

**16. A company recently announced the deployment of its retail website to a global audience. The website runs on multiple Amazon EC2 instances behind an elastic load balancer. The instances run in an auto scaling group across multiple availability zones. The company wants to provide its customers with different versions of content based on the devices that the customers use to access the website. Which combination of actions should a solutions architect take to meet these requirements?**
- A. Choose two. Configure Amazon CloudFront to cache multiple versions of the content. B Configure a host header in a network load balancer to forward traffic to different instances. C Configure a Lambda@Edge function to send specific objects to users based on the user agent header. D Configure AWS Global Accelerator. Forward requests to a network load balancer NLB configure the NLB to set up host-based routing to different EC2 instances. E balancer NLB configure the NLB to set up path-based routing to different EC2 instances. This question asks for a solution to serve different content to a global audience based on the user's device type. This requires two things. A mechanism to inspect the user's request to identify the device and a way to efficiently deliver the correct version of the content globally. Let's look at each multiple versions of the content. This is a correct solution. To serve different content versions efficiently on a global scale a content delivery network CDN like CloudFront is essential. CloudFront can be configured to cache different versions of the same object based on request characteristics such as headers. This is a necessary component of the overall solution. B different instances. This is an incorrect solution. A network load balancer NLB operates at the transport layer layer four and cannot inspect application layer HTTP headers like the host or user agent header. This type of routing is a feature of an application load balancer ALB. user agent header. This is a correct solution. Lambda@Edge allows you to run code at CloudFront's edge locations. This is the perfect mechanism to inspect the incoming request. Check the user agent header to determine the device type e.g. mobile or desktop and then modify the request to point to the correct version of the content before it is served from the cache or origin. ✅
- D. balancer, NLB. Configure the NLB to set up host-based is an incorrect solution. AWS Global Accelerator optimizes the network path, but does not inspect application content. Furthermore, an NLB cannot perform host-based routing.
- E. balancer, NLB. Configure the NLB to set up path-based is an incorrect solution. Similar to the other options, an NLB cannot perform path-based routing, as this is a layer 7 function. Therefore, the correct solutions are A and C.

---

**17. A company has deployed a database in Amazon RDS for MySQL. Due to increased transactions, the database support team is reporting slow reads against the DB instance and recommends adding a read replica. Which combination of actions should a solutions architect take before implementing this change? Choose two.**
- A. Enable bin log replication on the RDS primary node.
- B. source DB instance. This is an incorrect solution. Failover priority is a feature of Amazon Aurora Global Database, used to manage failover across regions. It is not a concept related to creating a standard read replica for RDS for MySQL. complete on the source DB instance. This is a correct solution. This is a documented best practice before creating a read replica. Long-running transactions can cause locks and significantly delay the initial snapshot process that RDS uses to create the replica, potentially causing the creation to fail or take a very long time.
- C. Allow long-running transactions to complete on the source DB instance. ✅
- D. available. This is an incorrect solution. Global tables are a feature of Amazon DynamoDB, not Amazon RDS for MySQL.
- E. mandatory prerequisite for creating a read replica for RDS for MySQL. The process of creating a replica begins with a snapshot of the source instance, and RDS can only take these snapshots if automatic backups are enabled. Therefore, the correct solutions are C and E. ✅

---

**18. A company has a three-tier web application that is deployed on AWS. The web servers are deployed in a public subnet in a VPC. The application servers and database servers are deployed in private subnets in the same VPC. The company has deployed a third-party virtual firewall appliance from AWS Marketplace in an inspection VPC. The appliance is configured with an IP interface that can accept IP packets. A solutions architect needs to integrate the web application with the appliance to inspect all traffic to the application before the traffic reaches the web server. Which solution will meet these requirements with the least operational overhead?**
- A. for packet inspection. This is an balancer is designed to distribute traffic to application targets, not to transparently insert a security appliance into the traffic flow. This would require complex routing configurations and is not the purpose-built service for this task.
- B. appliance for packet inspection. This is an incorrect solution. Similar to an NLB, an ALB is for distributing application traffic at layer 7 and is not the correct tool for transparently inserting a network firewall fleet.
- C. the transit gateway. This is an incorrect solution. While transit gateway is used in centralized inspection architectures, it is primarily for inspecting traffic between VPCs, east-west, or traffic going out to the internet, egress. Configuring it for incoming ingress traffic inspection is complex and has more operational overhead than the purpose-built solution.
- D. to the appliance. ✅

---

**19. A company has an application that runs on several Amazon EC2 instances. Each EC2 instance has multiple Amazon Elastic Block Store, Amazon EBS, data volumes attached to it. The application's EC2 instance configuration and data need to be backed up nightly. The application also needs to be recoverable in a different AWS region. Which solution will meet these requirements in the most operationally efficient way?**
- A. Write an AWS Lambda function that schedules nightly snapshots of the application's EBS volumes and copies the snapshots to a different region.
- B. resources. ✅
- C. approach is incomplete because it only adds the EBS volumes to the backup plan, not the EC2 instances. This would back up the data, but would fail to back up the instance configuration as required. zone. This is an incorrect solution for two reasons. First, like option A, it only backs up the EBS volumes and not the instance configuration. Second, it copies the snapshots to a different availability zone, not a different region. Copying to another AZ does not meet the requirement for regional disaster recovery. Therefore, the correct solution is

---

**20. A company has two VPCs named management and production. The management VPC uses VPNs through a customer gateway to connect to a single device in the data center. The production VPC uses a virtual private gateway with two attached AWS Direct Connect connections. The management and production VPCs both use a single VPC peering connection to allow communication between the applications. What should a solutions architect do to mitigate any single point of failure in this architecture?**
- A. and production VPCs. This is an incorrect solution. The two VPCs are already connected by a VPC peering connection, which is a highly available and redundant technology on the AWS backbone. Adding a VPN between them is unnecessary and does not address the on-premises connectivity issue.
- B. attach it to the management VPC. This is an incorrect solution. A VPC can only have one virtual private gateway attached to it at a time. Furthermore, the virtual private gateway itself is a redundant AWS component. The single point of failure is the on-premises device.
- C. Add a second set of VPNs to the management VPC from a second customer gateway device. ✅
- D. production VPC. This is an incorrect solution. It is not possible to have more than one active VPC peering connection between the same two VPCs. Also, the existing peering connection is already highly available and is not the single point of failure. Therefore, the correct solution is

---

**21. A company needs to integrate with a third-party data feed. The data feed sends a webhook to notify an external service when new data is ready for consumption. A developer wrote an AWS Lambda function to retrieve data when the company receives a webhook callback. The developer must make the Lambda function available for the third party to call. Which solution will meet these requirements with the most operational efficiency?**
- A. This is the correct solution. A Lambda function URL is a built-in feature that provides a dedicated public HTTPS endpoint for a Lambda function. It is the simplest and most direct way to invoke a function over HTTP without needing any other services like API Gateway or a load balancer. This approach has the absolute least operational overhead.
- B. webhook. This is an incorrect solution. While an ALB can be configured to invoke a Lambda function, it is a much more complex solution. It requires setting up a VPC, public subnets, the load balancer, and a target group. This is significant operational overhead for a simple webhook requirement and is not the most efficient option.
- C. the third party for the webhook. This is an incorrect solution. SNS topics do not have public host names that can receive generic webhook callbacks. A third party cannot directly publish to an SNS topic via a simple HTTPS POST request without using the AWS SDK and proper credentials.
- D. party for the webhook. This is an incorrect solution. Similar to SNS, SQS queues are not exposed via a public host name for webhooks. Access to SQS is through the AWS API, not a simple HTTPS endpoint. Therefore, the correct ✅

---

**22. A company has 700 TB of backup data stored in network attached storage NAS in its data center. This backup data need to be accessible for infrequent regulatory requests and must be retained 7 years. The company has decided to migrate this backup data from its data center to AWS. The migration must be complete within 1 month. The company has 500 megabits per second of dedicated bandwidth on its public internet connection available for data transfer. What should a solutions architect do to migrate and store the data at the lowest cost?**
- A. Glacier Deep Archive. ✅
- B. to copy the data from on premises to Amazon S3 Glacier. This is an incorrect solution. A VPN connection would still be limited by the 500 megabits per second network bandwidth and would not meet the 1-month deadline. Additionally, you cannot copy data directly to Amazon S3 Glacier using the standard AWS CLI S3 commands. Data must first be uploaded to another S3 storage class.
- C. the data to Amazon S3. Use the lifecycle S3 Glacier Deep Archive. This is an incorrect solution. Provisioning a Direct Connect connection does not increase the available bandwidth. It only provides a private link. The transfer would still be too slow. Furthermore, setting up a new Direct Connect connection often takes longer than 1 month.
- D. Use AWS Data Sync to transfer the data and deploy a Data Sync Agent on premises. Use the Data Sync task to copy files from the on premises NAS storage to Amazon S3 Glacier. This is an incorrect solution. AWS Data Sync is a network-based transfer service and would second bandwidth, failing to meet the timeline. Also, like the AWS CLI, it does not write directly to Amazon S3 Glacier. Therefore, the correct solution is

---

**23. A company must migrate 20 terabytes of data from a data center to the AWS Cloud within 30 days. The company's network bandwidth is limited to 15 megabits per second and cannot exceed 70% utilization. What should a solutions architect do to meet these requirements?**
- A. Use AWS Snowball. This is the correct data transport service that uses secure, rugged devices to transfer large amounts of data. The company can order a Snowball device, load the 20 terabytes of data onto it locally at high speed, and ship it to AWS. This process easily fits within the 30-day timeline and completely bypasses the slow network connection.
- B. Use AWS Data Sync. This is an incorrect solution. AWS Data Sync is a network-based data transfer service. While it can optimize and accelerate transfers, it is still fundamentally limited by the available network bandwidth. Since the network is too slow to meet the deadline, Data Sync is not a viable option.
- C. Use a secure VPN connection. This is an incorrect solution. A VPN provides a secure tunnel for data transfer over the internet, but does not increase the network bandwidth. The transfer would still be limited by the 15 megabits per second connection and would fail to meet the 30-day deadline.
- D. Transfer Acceleration optimizes the network path over the AWS global network to reduce latency, but it cannot overcome the initial bandwidth bottleneck at the company's data center. The transfer speed would second connection. Therefore, the Use AWS Snowball. ✅

---

**24. A company is concerned that two NAT instances in use will no longer be able to support the traffic needed for the company's application. A solutions architect wants to implement a solution that is highly available, fault-tolerant, and automatically scalable. What should the solutions architect recommend?**
- A. solution. While replacing NAT instances with managed NAT gateways is the correct approach, placing both gateways in the same availability zone creates a single point of failure. If that availability zone experiences an outage, all outbound internet connectivity will be lost.
- B. different availability zones. This is an incorrect solution. This describes a complex, self-managed approach to make NAT instances highly available. A managed NAT gateway provides all of this functionality out of the box with significantly less operational overhead. availability zones. This is the correct solution. A NAT gateway is a fully managed AWS service that is fault-tolerant and automatically scales its bandwidth. By deploying a NAT gateway in each of two different availability zones and configuring the route tables for the subnets in each zone to use their local gateway, the company achieves a highly available and resilient architecture. This is the AWS best practice.
- C. availability zones. ✅
- D. Replace the two NAT instances with spot instances in a network load balancer. This is an incorrect solution. Spot instances can be interrupted with short notice, making them unsuitable for critical network infrastructure like a NAT device where consistent availability is required. Therefore, the correct solution is

---

**25. A company has a web application hosted over 10 Amazon EC2 instances with traffic directed by Amazon Route 53. The company occasionally experiences a timeout error when attempting to browse the application. The networking team finds that some DNS queries return IP addresses of unhealthy instances, resulting in the timeout error. What should a solutions architect implement to overcome these timeout errors?**
- A. Create a Route 53 simple routing policy record for each EC2 instance. Associate a health check with each record. ✅
- B. Create a route 53 failover routing record. This is an incorrect solution. A failover routing policy is for an active-passive configuration, not for distributing traffic across a fleet of 10 active instances.
- C. instances. This is an incorrect solution. While CloudFront is beneficial for caching and global delivery, the primary and purpose-built service for managing the health and traffic distribution to a fleet of EC2 instances is a load balancer. An ALB provides more robust and direct health checking for this specific use case.
- D. Create an application load balancer ALB with a health check in front of the EC2 instances. Route to the ALB from route 53. This is the correct solution. An application load balancer performs frequent fast health checks on its registered targets, the EC2 instances. If an instance fails a health check, the ALB stops sending traffic to it almost instantaneously. Route 53 is then simplified to a single record pointing to the highly available ALB. This architecture removes the DNS caching issue and is the standard best practice for creating a highly available web application. Therefore, the correct 53.

---

**26. A company hosts its multi-tier applications on AWS. For compliance, governance, auditing, and security, the company must track configuration changes on its AWS resources and record a history of API calls made to these resources.**
- A. What should a solutions Use AWS CloudTrail to track configuration changes and AWS Config to record API calls.
- B. calls. This is the correct solution. AWS Config is the service designed to monitor and record the configurations of AWS resources and track how they change over time. AWS CloudTrail is the service designed to record all API activity within an AWS account, providing a history of who did what and when. This option correctly maps each requirement to its purpose-built service.
- C. API calls. This is an incorrect solution. While the first part is correct, Amazon CloudWatch is a monitoring and observability service for performance metrics and logs, not the primary service for creating an audit trail of API calls. AWS CloudTrail is the correct service for recording API call history. ✅
- D. CloudWatch to record API calls. This is an incorrect solution. This option incorrectly assigns both tasks. AWS CloudTrail is for API calls, not configuration changes, and Amazon CloudWatch is not the primary service for recording API call history for auditing purposes. Therefore, the calls.

---

**27. A company needs to create an Amazon Elastic Kubernetes Service, Amazon EKS, cluster to host a digital media streaming application. The EKS cluster will use a managed node group that is backed by Amazon Elastic Block Store, Amazon EBS volumes for storage. The company must encrypt all data at rest by using a customer-managed key that is stored in AWS Key Management Service, AWS KMS. Which combination of actions will meet this requirement with the least operational overhead?**
- A. Choose two. Use a Kubernetes plugin that uses the customer-managed key to perform data encryption.
- B. key. This is an incorrect solution. It is not possible to enable encryption on an existing unencrypted EBS volume directly. This would require a complex manual process of creating snapshots and copying them to new encrypted volumes, which is not a low-overhead solution.
- C. as the default key. This is a correct solution. Enabling EBS encryption by default is a simple account-level setting that ensures all new EBS volumes created in the region are automatically encrypted. By setting the default key to the required customer-managed key, this step automatically enforces the encryption requirement with no ongoing effort. ✅
- D. permission to the customer-managed key. Associate the role with the key to encrypt the EBS volumes, it needs explicit permission. This is granted by attaching an IAM policy with the necessary KMS permissions to the EKS cluster's IAM role. This is a required step for the encryption process to succeed. ✅
- E. Store the customer-managed key as a Kubernetes secret in the EKS cluster. Use the customer-managed key to encrypt the EBS volumes. This is an incorrect solution. This misunderstands how AWS KMS and EBS encryption work. EBS encryption is an AWS infrastructure level operation that uses IAM roles for permission to KMS, not Kubernetes secrets. Therefore, the correct solutions are C and D.

---

**28. A company recently created a disaster recovery site in a different AWS region. The company needs to transfer large amounts of data back and forth between NFS file systems in the two regions on a periodic basis.**
- A. Which solution will meet Use AWS DataSync.
- B. Use AWS Snowball devices. This is an incorrect solution. AWS Snowball is a physical data transport service intended for one-time, large-scale data migrations, especially when network connectivity is a limiting factor. It is not a practical or efficient solution for periodic, recurring data transfers between two AWS regions.
- C. Set up an SFTP server on Amazon EC2. would be a self-managed solution that requires significant operational overhead. The company would be responsible for provisioning, managing, securing, and scaling the EC2 instances, as well as scripting the transfer logic. This is the opposite of a low-overhead solution.
- D. Use AWS Database Migration Service. AWS DMS. This is an incorrect solution. AWS DMS is a service for migrating databases, not file systems. The source and destination in this scenario are NFS file systems, so DMS is the wrong tool for the job. Therefore, the correct Use AWS Data Sync. ✅

---

**29. A hospital wants to create digital copies for its large collection of historical written records. The hospital will continue to add hundreds of new documents each day. The hospital's data team will scan the documents and will upload the documents to the AWS cloud. A solutions architect must implement a solution to analyze the documents, extract the medical information, and store the documents so that an application can run SQL queries on the data. The solution must maximize scalability and operational efficiency. Which combination of steps should the solutions architect take to meet these requirements? Choose two.**
- A. database. This is an incorrect solution for the storage and query part. A self-managed database on a single EC2 instance is not scalable or operationally efficient. It would require manual effort for scaling, backups, and high availability.
- B. query the data. This is a correct solution for the storage and query part. This describes a serverless analytics architecture. Storing the extracted structured data in Amazon S3 is highly scalable and durable. Amazon Athena is a serverless query service that allows you to run standard SQL queries directly on data in S3. This is a highly scalable and operationally efficient solution. ✅
- C. information. This is an incorrect solution for the processing part. This would require the company to build and maintain its own OCR and medical NLP software on a fleet of EC2 instances, which is a significant operational and development effort, especially when managed AWS AI services are available. text. This is an incorrect solution because it uses the wrong AI services. While Amazon Recognition can detect text, Amazon Textract is the purpose-built service for OCR. More importantly, Amazon Transcribe Medical is for converting medical speech, audio, to text, not for analyzing text from a document.
- D. Create an AWS Lambda function that runs when new documents are uploaded. Use Amazon Recognition to convert the documents to raw text. Use Amazon Transcribe Medical to detect and extract relevant medical information from the text.
- E. is a correct solution for the processing part. This is a fully serverless and managed AI pipeline. A Lambda function provides the event-driven compute. Amazon Textract is the correct service for extracting text from scanned documents, OCR. Amazon Comprehend Medical is the correct service for analyzing text and extracting medical entities and information, NLP. This approach is scalable and has minimal operational overhead. Therefore, the correct solutions are B and E. ✅

---

**30. An online learning company is migrating to the AWS cloud. The company maintains its student records in a PostgreSQL database. The company needs a solution in which its data is available and online across multiple AWS regions at all times. Which solution will meet these requirements with the least amount of operational overhead?**
- A. Migrate the PostgreSQL database to a PostgreSQL cluster on Amazon EC2 instances. ✅
- B. with the Multi-AZ feature turned on. This is an incorrect solution. The RDS Multi-AZ feature provides high availability by creating a standby replica in a different availability zone within the same AWS region. It does not make the data available across multiple regions.
- C. This is the correct solution. Amazon RDS has a fully managed feature to create a cross-region read replica. This provides a continuously updated read-only copy of the database that is online and available in a second region. AWS manages the secure connection and data replication, meeting the requirements with the least operational overhead.
- D. another region. This is an incorrect solution. Copying snapshots to another region is a valid disaster recovery strategy, but it does not meet the requirement for the data to be available and online across multiple AWS regions at all times. A snapshot is a backup and would need to be restored to a new instance to become online, which takes time. Therefore, the correct solution is Thanks for watching. If you found this video interesting and helpful, please like, share, and subscribe to our channel. See you in the next video. Happy learning.

---

**31. A company is using Amazon Route 53 latency based routing to route requests to its UDP based application for users around the world. The application is hosted on redundant servers in the company's on- premises data centers in the United States, Asia, and Europe. The company's compliance requirements state that the application must be hosted on premises. The company wants to improve the performance and availability of the application. What should a solutions architect do to meet these requirements?**
- A. Configure three network load balancers NLBs in the three AWS regions to address the on premises accelerator DNS. This is the correct solution. The application is UDP based. So a network load balancer NLB which operates at layer 4 and supports UDP is the correct choice of load balancer. AWS global accelerator is the service designed to improve the performance and availability of global applications by routing traffic over the AWS private network. It can use NLBs as endpoints even if those NLBs target on premises IP addresses. This combination provides the best performance and availability for a UDP application. ✅
- B. Configure three accelerator by using AWS global accelerator. This is an incorrect solution. An application load balancer ALB operates at layer 7 and supports only HTTP and HTTPS traffic. It does not support the UDP protocol.
- C. Configure three network load balancers, NLBs. Use it as an origin for an Amazon CloudFront distribution. This is an incorrect solution. While an NLB is the correct type of load balancer, Amazon CloudFront is a content delivery network CDN designed for caching and delivering HTTP/HTTPS content. It does not support generic UDP based application traffic.
- D. Configure three application load answers. ALBs. Use it as an origin for an Amazon CloudFront distribution. This is an incorrect solution for two reasons. First, an ALB does not support UDP. Second, CloudFront does not support UDP application traffic. Therefore, the correct solution is a configure three AWS regions to address the on- premises using AWS Global Accelerator and accelerator DNS.

---

**32. A company runs an application using Amazon ECS. The application creates resized versions of an original image and then makes Amazon S3 API calls to store the resized images in Amazon S3. How can a solutions architect ensure that the application has permission to access Amazon S3?**
- A. Update the S3 role in AWS IM to allow read/write access from Amazon ECS and then relaunch the container.
- B. Create an IM role with S3 permissions and then specify that role as the task ro in the task definition. ✅
- C. Create a security group that allows access from Amazon ECS to Amazon S3 and update the launch This is an incorrect solution. A security group is a virtual firewall that controls network traffic, eg inbound and outbound ports and IP addresses. It does not grant the IM permissions that are required to authenticate and authorize API calls to AWS services like Amazon S3. D create an IM user with S3 permissions and then relaunch the Amazon EC2 instances for the ECS cluster while logged in as this account. This is an incorrect solution. Using long-term IM user credentials, access keys within an application or on an EC2 instance is a major security anti-attern. The most secure method is to use temporary credentials provided by an IM role. Therefore, the correct solution is
- D. Create an IM user with S3 permissions and then relaunch the Amazon EC2 instances for the ECS cluster while logged in as this account. This question asks for the standard and most secure method to grant an application running inside an Amazon ECS container the necessary permissions to interact with Amazon S3. Let's look at each option. then relaunch the container. This is an incorrect solution. The term S3 ro is not a standard IM concept. Permissions are granted to an identity like a role for an ECS task to access a service like S3. The wording is imprecise and does not describe the correct mechanism. B create an IM role with S3 permissions and then specify that role as the task ro in the task definition. This is the correct solution. This is the AWS best practice for granting permissions to ECS tasks. An IM role is created with a policy that allows the required S3 actions. This role is then associated with the ECS task via the task roll parameter in the task definition. The application running in the container automatically receives temporary secure credentials from this role to make API calls to S3.

---

**33. A company runs demonstration environments for its customers on Amazon EC2 instances. Each environment is isolated in its own VPC. The company's operations team needs to be notified when RDP or SSH access to an environment has been established. Which solution meets these requirements?**
- A. Configure Amazon CloudWatch Application Insights to create AWS Systems Manager ops items when RDP or SSH access is detected. This is an incorrect solution. CloudWatch application insights is a service for monitoring applications and their underlying resources like SQL server ornet applications. It is not designed to monitor network level events like a new SSH or RDP connection.
- B. configure the EC2 instances with an IM instance profile that has an IM role with the Amazon SSM managed instance core policy attached. This is an incorrect solution. This configuration enables the use of AWS systems manager session manager which is a secure alternative to SSH and RDP. It does not provide a mechanism to detect when traditional SSH or RDP connections are made.
- C. Publish VPC flow logs to Amazon CloudWatch logs. Create required metric filters. Create an Amazon CloudWatch metric alarm with a notification action for when the alarm is in the alarm state. ✅
- D. Configure an Amazon event bridge rule to listen for events of type EC2 instance state change notification. Configure an Amazon simple notification service Amazon SNS topic as a target. Subscribe the operations team to the topic. This is an incorrect solution. The EC2 instance state change notification event is triggered when an instance starts, stops, or terminates. It does not provide any information about network connections made to the instance such as an established SSH or RDP session. Therefore, the correct solution is

---

**34. A company is launching an application on AWS. The application uses an application load balancer ALB to direct traffic to at least two Amazon EC2 instances in a single target group. The instances are in an autoscaling group for each environment. The company requires a development environment and a production environment. The production environment will have periods of high traffic. Which solution will configure the development environment most cost effectively?**
- A. Reconfigure the target group in the development environment to have only one EC2 instance as a target.
- B. Change the ALB balancing algorithm to least outstanding requests. This is an incorrect solution. The load balancing algorithm determines how traffic is distributed among the running instances. It does not affect the number of instances that are running and therefore has no impact on cost.
- C. Reduce the size of the EC2 instances in both environments. This is an incorrect solution. While reducing the instance size in the development environment would save costs, this option also suggests reducing the size in the production environment. The production environment has periods of high traffic and may require the larger instance size for performance. Modifying production is unnecessary and potentially harmful.
- D. Reduce the maximum number of EC2 instances in the development environments autoscaling group. ✅

---

**35. A company has a popular gaming platform running on AWS. The application is sensitive to latency because latency can impact the user experience and introduce unfair advantages to some players. The application is deployed in every AWS region. It runs on Amazon EC2 instances that are part of autoscaling groups configured behind application load balancers ALBs. A solution's architect needs to implement a mechanism to monitor the health of the application and redirect traffic to healthy endpoints. Which solution meets these requirements. A configure an accelerator in AWS global accelerator. Add a listener for the port that the application listens on and attach it to a regional endpoint in each region.**
- A. Configure an accelerator a regional endpoint in each region. add the ALB as the endpoint. This is the correct solution. AWS Global Accelerator is designed for this exact use case. It provides static IP addresses and routes user traffic over the highly available and congestion-free AWS Global network, reducing latency and jitter, which is critical for gaming. It performs continuous health checks on its endpoints, the regional ALBs, and automatically fails over to the next best healthy endpoint in seconds, ensuring high availability. ✅
- B. Create an This is an incorrect solution. Amazon CloudFront is a content delivery network CDN optimized for caching HTTP/Scontent. While it can improve performance for web assets, it is not the primary service for optimizing the network path for a transactional latency sensitive application like a real-time game. AWS Global Accelerator is the superior choice for this use case.
- C. Create an specify Amazon S3 as the origin server. This is an incorrect solution. This describes an architecture for serving static content from S3. The question states the application runs on EC2 instances behind ALBs. So this solution is irrelevant to the existing architecture.
- D. Configure an Amazon DynamoDB database to serve as the data store for the application. This is an incorrect solution. This describes a database performance optimization strategy. The question is about network routing, health checking, and improving global application latency, not about database performance. Therefore, the correct solution is a configure an accelerator in AWS global accelerator. Add a listener for the port that the the ALB as the endpoint.

---

**36. A solutions architect needs to design a new micros service for a company's application. Clients must be able to call an HTTPS endpoint to reach the micros service. The micros service also must use AWS identity and access management IM to authenticate calls. The solutions architect will write the logic for this micros service by using a single AWS lambda function that is written in go 1.x. Which solution will deploy the function in the most operationally efficient way?**
- A. Create an Amazon API gateway rest API. Configure the method to use the lambda function. Enable IM authentication on the API. This is the correct solution. Amazon API gateway is a fully managed service design to create, publish, and secure APIs. It provides a managed HTTPS endpoint, integrates natively with AWS Lambda, and has a built-in option to enforce IM authentication on API calls. This is a standard robust and operationally efficient pattern for building serverless microservices. ✅
- B. Create a lambda function URL for the authentication type. This is an incorrect solution. While a Lambda function URL does provide a direct HTTPS endpoint with IM authentication and is very operationally efficient, Amazon API gateway is the more complete and featurerich service for building a production microser API. API gateway provides additional essential features like custom domains, throttling, caching and usage plans which are typically required for a formal API. Therefore, it is the more standard and robust choice for this use case.
- C. Create an Amazon edge function. This is an incorrect solution. Lambda at edge is intended for customizing content delivery at the edge, not for hosting a back-end micros service. This approach would also require writing custom code to validate IM signatures, which is complex and has high operational overhead compared to the managed IM authorizer. in API gateway.
- D. Create an Amazon CloudFront distribution. Deploy the function to CloudFront functions. Specify AWS_IM as the authentication type. This is an incorrect solution. CloudFront functions are even more limited than Lambda at edge and are not suitable for running a Go application or for this type of back-end logic. They also do not have a built-in IM authentication type. Therefore, the correct solution is a create an Amazon API gateway rest API. the API.

---

**37. A company has an online gaming application that has TCP and UDP multiplayer gaming capabilities. The company uses Amazon Route 53 to point the application traffic to multiple network load balancers, NLBs, in different AWS regions. The company needs to improve application performance and decrease latency for the online game in preparation for user growth. Which solution will meet these requirements?**
- A. Add an Amazon CloudFront distribution in front of the NLBs. Increase the cache control max age parameter. This is an incorrect solution. Amazon CloudFront is a content delivery network CDN designed for caching and delivering HTTP/S content. It does not support generic TCP and UDP traffic which is required for the gaming application.
- B. Replace the NLBs with application load balancers. ALBs. Configure route 53 to use latency based routing. This is an incorrect solution. Application load balancers, ALBs, operate at the application layer, layer 7, and only support HTTP and HTTPS protocols. They do not support the UDP protocol, which the gaming application requires.
- C. Add AWS Global Accelerator in front of the NLBs. to use the correct listener ports. ✅
- D. Add an Amazon API gateway endpoint behind the NLBs. Enable API caching. Override method caching for the different stages. API gateway is a service for creating and managing APIs over HTTP/S. It does not handle TCP or UDP traffic and is not relevant to improving the network performance for a realtime gaming application. Therefore, the correct solution is

---

**38. A company has a legacy data processing application that runs on Amazon EC2 instances. Data is processed sequentially, but the order of results does not matter. The application uses a monolithic architecture. The only way that the company can scale the application to meet increased demand is to increase the size of the instances. The company's developers have decided to rewrite the application to use a microservices architecture on Amazon Elastic Container Service. Amazon ECS. What should a solutions architect recommend for communication between the microservices?**
- A. Create an Amazon simple Q service Amazon SQSQ. Add code to the data producers and send data to the queue. Add code to the data consumers to process data from the queue. ✅
- B. Create an Amazon simple notification service Amazon SNS topic. Add code to the data producers and publish notifications to the topic. Add code to the data consumers to subscribe to the topic. SNS is a pub/sub service that delivers a message to all of its subscribers. A fanout pattern. This is not suitable for task processing as it would cause every consumer to receive and process the same data leading to massive duplication of work.
- C. Create an AWS Lambda function to pass messages. Add code to the data producers to call the Lambda function with a data object. add code to the data consumers to receive a data object that is passed from the lambda function. This is an incorrect solution. Using a lambda function as a message broker is an anti-attern. It would require writing custom logic for queuing, error handling, and retries. Essentially rebuilding the functionality that SQS provides as a managed service.
- D. Create an Amazon Dynamo DB table. Enable DynamoDB streams. Add code to the data producers to insert data into the table. Add code to the data consumers to use the DynamoDB streams API to detect new table entries and retrieve the data. This is an incorrect solution. While DynamoDB streams can be used to react to data changes, using it purely as a message bus for task processing is more complex than using SQS. SQS is the purpose-built service for queuing and decoupling application components. Therefore, the correct solution is a create an Amazon simple Q queue. Add code to the data consumers to process data from the queue.

---

**39. A company is building a game system that needs to send unique events to separate leaderboard, matchmaking, and authentication services concurrently. The company needs an AWS event-driven system that guarantees the order of the events. Which solution will meet these requirements?**
- A. Amazon EventBridge event bus.
- B. Amazon simple notification service Amazon SNS FIFO topics. ✅
- C. Amazon simple notification service Amazon SNS standard topics. This is an incorrect solution. SNS standard topics provide a fanout mechanism but they only offer best effort ordering and do not provide a strict guarantee that events will be delivered in the order they were sent.
- D. Amazon simple Q service Amazon SQS FIFOQs. This is an incorrect solution. While SQS FIFOQs do guarantee the order of events, SQS is a queuing service, not a pub/sub service. A single message sent to an SQSQ is consumed by only one consumer. It cannot be used to deliver the same event to three different services concurrently. Therefore, the correct solution is

---

**40. A company is migrating its workloads to AWS. The company has transactional and sensitive data in its databases. The company wants to use AWS cloud solutions to increase security and reduce operational overhead for the databases. Which solution will meet these requirements?**
- A. Migrate the databases to Amazon EC2. Use an AWS key management service. AWS KMS AWS managed key for encryption. This is an incorrect solution. Running a database on a self-managed EC2 instance significantly increases operational overhead. The company would be responsible for patching, backups, high availability and software updates which contradicts the requirement to reduce operational overhead. B migrate the databases to Amazon RDS. Configure encryption at rest. This is the correct solution. Amazon RDS is a fully managed relational database service. It handles routine tasks like patching, backups, and failover, which greatly reduces operational overhead. RDS also provides robust security features, including the ability to easily enable encryption at rest using AWSKMS to protect sensitive data. This solution meets both requirements.
- B. Migrate the databases to Amazon RDS configure encryption at rest. ✅
- C. Migrate the data to Amazon S3. Use Amazon Macy for data security and protection. This is an incorrect solution. Amazon S3 is an object store, not a transactional database. It is not suitable for running the company's transactional workloads. Amazon Macy is a data discovery service, not a database hosting solution.
- D. Migrate the database to Amazon RDS. Use Amazon CloudWatch logs for data security and protection. This is an incorrect solution. While Amazon RDS is the correct service for hosting the database, Amazon CloudWatch Logs is a monitoring service for logs and metrics. It is used for auditing and observability, but it does not provide the core data protection feature of encryption at rest for the database itself. Therefore, the correct solution is

---

**41. An entertainment company is using Amazon Dynamo DB to store media metadata. The application is read inensive and experiencing delays. The company does not have staff to handle additional operational overhead and needs to improve the performance efficiency of DynamoDB without reconfiguring the architect recommend to meet this requirement?**
- A. Use Amazon Elastic for Reddus.
- B. Use Amazon DynamoDB Accelerator DAX. ✅
- C. replicate data by using DynamoDB global tables. This is an incorrect solution. DynamoDB global tables are designed to provide low latency reads for globally distributed applications by replicating the table across multiple AWS regions. This is not the primary solution for accelerating in region read performance for a read intensive application. DAX is the purpose-built service for this.
- D. Use Amazon Elastic for me with auto discovery enabled. This is an incorrect solution. Similar to option A, using Elastic for Memake would require reconfiguring the application to add caching logic which is explicitly forbidden by the questions requirements. Therefore, the correct solution is

---

**42. A company is implementing a shared storage solution for a gaming application that is hosted in the AWS cloud. The company needs the ability to use Luster clients to access data. The solution must be fully managed. Which solution meets these requirements?**
- A. Create an AWS data sync task that shares the data as a mountable file system. mount the file system to the application server. This is an incorrect solution. AWS data sync is a data migration service used to move data between locations. It does not provide a mountable file system for applications to use as primary storage.
- B. Create an AWS storage gateway file gateway. Create a file share that uses the required client protocol. Connect the application server to the fileshare. This is an incorrect solution. An AWS storage gateway file gateway provides file shares using the NFS or SMB protocols. It does not support the Luster protocol.
- C. Create an Amazon Elastic File System, Amazon EFS file system, and configure it to support Luster. Attach the file system to the origin server. Connect the application server to the file system. This is an incorrect solution. Amazon EFS is a managed file system that uses the NFS protocol. Cannot be configured to support the Luster protocol.
- D. Create an Amazon FSX for Lustre file system. Attach the file ✅

---

**43. A company has a three- tier application on AWS that ingests sensor data from its users devices. The traffic flows through a network load balancer NLB, then to Amazon EC2 instances for the web tier, and finally to EC2 instances for the application tier. The application tier makes calls to a database. What should a solutions architect do to improve the security of the data in transit?**
- A. Configure a TLS listener. Deploy the server certificate on the NLB. ✅
- B. Configure AWS Shield advanced. Enable AWS WAF on the NLB. This is an incorrect solution. AWS Shield is a DOS protection service and AWS WAF is a web application firewall for protecting against attacks like SQL injection. Neither of these services is responsible for encrypting data in transit. Additionally, AWS WAF cannot be directly enabled on a network load balancer.
- C. Change the load balancer to an application load balancer ALB. Enable AWSW AF on the ALB. This is an incorrect solution. While an ALB is often used for web traffic, this option is incomplete. Simply enabling AWS WAF does not encrypt the traffic. You would still need to configure a TLS/HTTPS listener on the ALB which is the primary action required for encryption. Option A is more direct and accurate.
- D. Encrypt the Amazon Elastic Block Store Amazon EBS volume on the EC2 instances by using AWS key management service AWSKMS. This is an incorrect solution. EBS encryption protects data at rest. data stored on the disk. The question specifically asks for a solution to secure data in transit data moving over the network. Therefore, the correct solution is

---

**44. An e-commerce company has noticed performance degradation of its Amazon RDS-based web application. The performance degradation is attributed to an increase in the number of readonly SQL queries triggered by business analysts. A solutions architect needs to solve the problem with minimal changes to the existing web application. What should the solutions architect recommend?**
- A. Export the data to Amazon DynamoDB and have the business analysts run their queries. DynamoDB is a NoSQL database and does not support the SQL queries that the business analysts are using. This would require them to rewrite all their queries and change their tools. ✅
- B. load the data into Amazon Elasticache and queries. This is an incorrect solution. Amazon Elastic is an in-memory key value store used for caching. It does not support SQL queries and is not suitable for running analytical reports.
- C. Create a read replica of the primary database and have the business analysts run their queries. This is the correct solution. An Amazon RDS read replica is a readonly copy of the primary database specifically designed to handle read heavy workloads like reporting. By directing the analyst queries to the read replica, the read load is removed from the primary database. This allows the primary database to dedicate its resources to the web application resolving the performance issue. This requires no changes to the web application itself. Only the analysts need to point their tools to a new database endpoint.
- D. Copy the data into an Amazon Redshift cluster and have the Amazon Redshift is a powerful data warehouse that supports SQL, setting it up for this purpose would be overly complex. It would require establishing an ETL extract, transform, load process to move data from RDS to Redshift. A simple read replica is a much more direct, cost-effective, and low overhead solution for this specific problem. run their queries.

---

**45. A solution's architect observes that a nightly batch processing job is automatically scaled up for 1 hour before the desired Amazon EC2 capacity is reached. The peak capacity is the same every night and the batch jobs always start at 1:00 a.m. The solutions architect needs to find a cost-effective solution that will allow for the desired EC2 capacity to be reached quickly and allow the autoscaling group to scale down after the batch jobs are complete. What should the solutions architect do to meet these requirements?**
- A. Increase the minimum capacity for the autoscaling group.
- B. Increase the maximum capacity for the autoscaling group.
- C. Configure scheduled scaling to scale up to the desired compute level. ✅
- D. Change the scaling policy to add more EC2 instances during each scaling operation.

---

**46. A new employee has joined a company as a deployment engineer. The deployment engineer will be using AWS cloud formation templates to create multiple AWS resources. A solutions architect wants the deployment engineer to perform job activities while following the principle of lease privilege. Which combination of actions should the solutions architect take to accomplish this goal?**
- A. Choose two. Have the deployment engineer use AWS account root user credentials for performing AWS cloud for stack operations.
- B. Create a new IM user for the deployment engineer and add the IM user to a group that has the power user's IM policy attached.
- C. Create a new IM user for the deployment engineer and add the IM user to a group that has the administrator access IM policy attached.
- D. Create a new IM user for user to a group that has an IM policy that allows AWS cloud for actions only. ✅
- E. create an IM role for the deployment engineer to explicitly define the permissions specific to the AWS cloud for stack and launch stacks using that IM role. ✅

---

**47. A company's infrastructure consists of Amazon EC2 instances and an Amazon RDSDB instance in a single AWS region. The company wants to back up its data in a separate region. Which solution will meet these requirements with the least operational overhead?**
- A. Use AWS backup to copy EC2 backups and RDS backups to the separate region. ✅
- B. Use Amazon Data Life Cycle Manager, Amazon DLM to copy EC2 backups and RDS backups to the separate region.
- C. Create Amazon machine images AMIs of the EC2 instances. Copy the AMIs to the separate region. Create a read replica for the RDSDB instance in the separate region.
- D. Create Amazon Elastic Block Store Amazon EBS snapshots. Copy the EBS snapshots to the separate region. Create RDS snapshots. Export the RDS snapshots to Amazon S3. Configure S3 cross region replication CRR to the separate region.

---

**48. for image sharing. The application uses an Amazon EC2 instance for the front-end layer, another EC2 instance for the application layer, and a 30 EC2 instance for a MySQL database. A solution's architect must design a scalable and highly available solution that requires the least amount of change to the application. Which solution meets these requirements?**
- A. Use Amazon S3 to host the front-end layer. Use AWS Lambda functions for the application layer. Move the database to an Amazon DynamoDB table. Use Amazon S3 to store and serve users images.
- B. Use load balanced multi-AZ AWS elastic beantock environments for the front-end layer and the application layer. Move the database to an Amazon RDSDB instance with multiple read replicas to serve users images.
- C. Use Amazon S3 to host the front-end layer. Use a fleet of EC2 instances in an autoscaling group for to a memory optimized instance type to store and serve users images.
- D. Use load balanced multi-AZ AWS elastic beantock environments for the front-end layer and the application layer. Move the database to an Amazon RDS multi-AZDB instance. Use Amazon S3 to store and serve users images. ✅

---

**49. A company observes an increase in Amazon EC2 costs in its most recent bill. The billing team notices unwanted vertical scaling of instance types for a couple of EC2 instances. A solutions architect needs to create a graph comparing the last two months of EC2 costs and perform an in-depth analysis to identify the root cause of the vertical scaling. How should the solutions architect generate the information with the least operational overhead?**
- A. Use AWS budgets to create a budget report and compare EC2 costs based on instance types.
- B. Use cost explorer's granular filtering feature to perform an in-depth analysis of EC2 costs based on instance types. ✅
- C. Use graphs from the AWS billing and cost management dashboard to compare EC2 costs based on instance types for the last two months.
- D. Use AWS cost and usage reports to create a report and send it to an Amazon S3 bucket. Use Amazon Quicksite with Amazon S3 as a source to generate an interactive graph based on instance types.

---

**50. A company has deployed a web application on AWS. The company hosts the back-end database on Amazon RDS for MySQL with a primary DB instance and five read replicas to support scaling needs. The read replicas must lag no more than 1 second behind the primary DB instance. The database routinely runs scheduled stored procedures. As traffic on the website increases, the replicas experience additional lag during periods of peak load. A solutions architect must reduce the replication lag as much as possible. The solutions architect must minimize changes to the application code and must minimize ongoing operational overhead. Which solution will meet these requirements?**
- A. Migrate the database to Amazon Aurora MySQL. Replace the read replicas with Aurora replicas and configure Aurora Autoscaling. Replace the stored procedures with Aurora MySQL native functions. ✅
- B. Deploy an Amazon Elastic for Reddis cluster in front of the database. Modify the application to check the cache before the application queries the database. Replace the stored procedures with AWS Lambda functions.
- C. Migrate the database to a MySQL database that runs on Amazon EC2 instances. Choose large compute optimized EC2 instances for all replica nodes. Maintain the stored procedures on the EC2 instances.
- D. Migrate the database to Amazon Dynamo DB. Provision a large number of read capacity units RCUs to support the required throughput and configure on demand capacity scaling. Replace the stored procedures with DynamoDB streams.

---

**51. A company is building a new web-based customer relationship management application. The application will use several Amazon EC2 instances that are backed by Amazon Elastic Block Store, Amazon EBS volumes behind an application load balancer, ALB. The application will also use an Amazon Aurora database. All data for the application must be encrypted at rest and in transit. Which Use AWS key management service AWS KMS certificates on the ALB to encrypt data in transit.**
- A. Use AWS certificate manager ACM to encrypt the EBS volumes and Aurora database storage at rest.
- B. Use the AWS root account to log in to the AWS management console. Upload the company's encryption certificates. While in the root account, select the option to turn on encryption for all data at rest and in transit for the account.
- C. Use AWS key management service AWSKMS to encrypt the EBS volumes and Aurora database storage at rest. Attach an AWS certificate manager ACM certificate to the ALB to encrypt data in transit. ✅
- D. Use Bit Locker to encrypt all data at rest. Import the company's TLS certificate keys to AWS key management service AWSKMS. Attach the KMS keys to the ALB to encrypt data in transit.

---

**52. A transaction processing company has weekly scripted batch jobs that run on Amazon EC2 instances. The EC2 instances are in an autoscaling group. The number of transactions can vary, but the baseline CPU utilization that is noted on each run is at least 60%. The company needs to provision the capacity 30 minutes before the jobs run. Currently, engineers complete this task by manually modifying the autoscaling group parameters. The company does not have the resources to analyze the required capacity trends for the autoscaling group counts. The company needs an automated way to modify the autoscaling group's desired capacity. Which solution will meet these requirements with the least operational overhead?**
- A. Create a dynamic scaling policy for the autoscaling group. Configure the policy to scale based on the CPU utilization metric. Set the target value for the metric to 60%.
- B. Create a scheduled scaling policy for the autoscaling group. Set the appropriate desired capacity, minimum capacity, and maximum capacity. Set the recurrence to weekly. Set the start time to 30 minutes before the batch jobs run.
- C. Create a predictive scaling policy for the to scale based on forecast. Set the scaling metric to CPU utilization. Set the target value for the metric to 60%. In the policy, set the instances to pre-launch 30 minutes before the jobs run. ✅
- D. Create an Amazon event bridge event to invoke an AWS Lambda function when the CPU utilization metric value for the autoscaling group reaches 60%. Configure the Lambda function to increase the autoscaling group's desired capacity and maximum capacity by 20%.

---

**53. A company wants to create a mobile app that allows users to stream slow motion video clips on their mobile devices. Currently, the app captures video clips and uploads the video clips in raw format into an Amazon S3 bucket. The app retrieves these video clips directly from the S3 bucket. However, the videos are large in their raw format. Users are experiencing issues with buffering and playback on mobile devices. The company wants to implement solutions to maximize the performance and scalability of the app while minimizing operational overhead. Which combination of solutions will meet these requirements?**
- A. Choose two. deploy Amazon CloudFront for content delivery and caching. ✅
- B. Use AWS data sync to replicate the video files across AWS regions in other S3 buckets.
- C. Use Amazon Elastic Transcoder to convert the video files to more appropriate formats. ✅
- D. Deploy an autoscaling group of Amazon EC2 instances in local zones for content delivery and caching.
- E. Deploy an autoscaling group of Amazon EC2 instances to convert the video files to more appropriate formats.

---

**54. A company is conducting an internal audit. The company wants to ensure that the data in an Amazon S3 bucket that is associated with the company's AWS lake formation data lake does not contain sensitive customer or employee data. The company wants to discover personally identifiable information, PII or financial information, including passport numbers and credit card numbers. Which solution will meet these requirements?**
- A. Configure AWS audit manager on the account. Select the payment card for auditing. This is an incorrect solution. AWS audit manager is a service that helps you continuously audit your AWS usage to simplify how you assess risk and compliance. It is used to collect evidence and prepare for audits, but it does not scan the content of your S3 data for sensitive information. Therefore, it won't help you discover PII or credit card numbers inside your files. ✅
- B. Configure Amazon S3 inventory on the S3 bucket. Configure Amazon Athena to query the inventory. This is an incorrect solution. Amazon S3 inventory is a tool that provides a flat file list of your objects and their metadata. It does not inspect the actual content of the files. While Amazon Athena can query this inventory, it can only query the metadata, not the data itself. This won't help you find sensitive information inside the files.
- C. Configure Amazon Macy to run a data discovery job that uses managed identifiers for the required data types. This is the correct solution. Amazon Macy is a fully managed data security and data privacy service that uses machine learning and pattern matching to discover and protect sensitive data in your AWS environment. It has pre-built managed identifiers for many sensitive data types, including PII, passport numbers, and credit card numbers. You can configure Macy to run a data discovery job on your S3 bucket and it will automatically find and report on this sensitive data which is exactly what the internal audit requires. Thanks for watching. If you found this video interesting and helpful, please like, share, and subscribe to our channel. See you in the next video. Happy learning.
- D. Use Amazon S3 Select to run a report across the S3 bucket. This is an incorrect solution. Amazon S3 Select is a feature that allows you to run SQLite queries on S3 objects. It is a way to retrieve specific data from a single object or a small number of objects. But it is not a tool for a large scale automated data discovery across an entire bucket. This would be a manual and inefficient process.

---

**55. A company hosts a website on Amazon EC2 instances behind an application load balancer ALB. The website serves static content. Website traffic is increasing and the company is concerned about a potential increase in cost.**
- A. A create an Amazon CloudFront distribution to cache state files at edge locations. ✅
- B. Create an Amazon Elastic cluster. Connect the ALB to the Elastic cluster to serve cached files.
- C. Create an AWS WAF web ACL and associate it with the ALB. Add a rule to the web ACL to cache static files.
- D. Create a second ALB in an alternative AWS region. Route user traffic to the closest region to minimize data transfer costs.

---

**56. A company runs its application on an Oracle database. The company plans to quickly migrate to AWS because of limited resources for the database backup administration and data center maintenance. The application uses third-party database features that require privileged access. Which solution will help the company migrate the database to AWS most cost effectively?**
- A. Migrate the database to Amazon RDS for Oracle. Replace third-party features with cloud services.
- B. Migrate the database to Amazon RDS custom for Oracle. Customize the database settings to support thirdparty features. ✅
- C. Migrate the database to an Amazon EC2 Amazon machine image AMI for Oracle. Customize the database settings to support thirdparty features.
- D. Migrate the database to Amazon RDS for PostgreSQL by rewriting the application code to remove dependency on Oracle Apex.

---

**57. A company is building a new web-based customer relationship management application. The application will use several Amazon EC2 instances that are backed by Amazon Elastic Block Store, Amazon EBS, volumes behind an application load balancer, ALB. The application will also use an Amazon Aurora database. All data for the application must be encrypted at rest and in transit. Which solution will meet these requirements?**
- A. Use AWS key management service AWS KMS certificates on the ALB to encrypt data in transit. Use AWS certificate manager ACM to encrypt the EBS volumes and Aurora database storage at rest.
- B. Use the AWS root account to log in to the AWS management console. Upload the company's encryption certificates. While in the root account, select the option to turn on encryption for all data at rest and in transit for the account.
- C. to encrypt the EBS volumes and Aurora database storage at rest. Attach an AWS certificate manager ACM certificate to the ALB to encrypt data in transit. ✅
- D. Use Bit Locker to encrypt all data at rest. Import the company's TLS certificate keys to AWS key management service AWSKMS. Attach the KMS keys to the ALB to encrypt data in transit.

---

**58. A company previously migrated its data warehouse solution to AWS. The company also has an AWS Direct Connect connection. Corporate office users query the data warehouse using a visualization tool. The average size of a query returned by the data warehouse is 50 megabytes and each web page sent by the visualization tool is approximately 500 kilobyt. Result sets returned by the data warehouse are not cached. Which solution provides the lowest data transfer egress cost for the company?**
- A. A host the visualization tool on premises and query the data warehouse directly over the internet.
- B. Host the visualization tool in the same AWS region as the data warehouse. Access it over the internet. This is an incorrect solution. This solution has a major flaw. It suggests that users would access the tool from the corporate office over the internet while the tool is in the same region as the data warehouse. This would incur a high data transfer cost for every query result 50 megabytes sent from the tool to the user's browser which would be aggressed over the internet.
- C. Host the in the same AWS region. This is an incorrect solution. While this solution uses direct connect, it has a high cost due to the large amount of data transferred out of AWS. The query results 50 megabytes would still be eressed from AWS to the on- premises visualization tool, which would have a cost associated with it.
- D. Host the visualization tool in the same AWS region as the data warehouse and access it over a direct connect connection at a location in the same region. ✅

---

**59. A company is deploying a new application on Amazon EC2 instances. The application writes data to Amazon Elastic Block Store Amazon EBS volumes. The company needs to ensure that all data that is written to the EBS volumes is encrypted at rest. Which solution will meet this requirement?**
- A. Create an IM role that specifies EBS encryption. Attach the role to the EC2 instances.
- B. Create the EBS volumes as encrypted volumes. Attach the EBS volumes to the EC2 instances. ✅
- C. Create an EC2 instance tag that has a key of encrypt and a value of true. Tag all instances that require encryption at the EBS level.
- D. Create an AWS key management service. AWSKMS key policy that enforces EBS encryption in the account. Ensure that the key policy is active.

---

**60. A solutions architect is designing a company's disaster recovery DR architecture. The company has a MySQL database that runs on an Amazon EC2 instance in a private subnet with scheduled backup. The DR design needs to include multiple AWS regions. Which solution will meet these requirements with the least operational overhead?**
- A. Migrate the MySQL database to multiple EC2 instances. Configure a standby EC2 instance in the DR region. Turn on replication.
- B. Migrate the MySQL database to Amazon RDS. Use a multi-AZ deployment. Turn on read replication for the primary DB instance in the different availability zones.
- C. Migrate the MySQL database to an Amazon Aurora global database. Host the primary DB cluster in the primary region. Host the secondary DB cluster in the DR region. ✅
- D. Store the scheduled backup of the MySQL database in an Amazon S3 bucket that is configured for S3 cross region replication CRR. Use the data backup to restore the database in the DR region.

---

**61. A company's reporting system delivers hundreds of CSV files to an Amazon S3 bucket each day. The company must convert these files to Apache parquet format and must store the files in a transformed data bucket. Which solution will meet these requirements with the least development effort. Create an Amazon EMR cluster with Apache Spark installed. Write a Spark application to transform the data.**
- A. Use EMR file system EMRFS to write files to the transformed data bucket.
- B. Create an AWS glue crawler to discover the data. Create an AWS Glue extract, transform, and load ETL job to transform the data. Specify the transform data bucket in the output step. ✅
- C. Use AWS batch to create a job definition with bash syntax to transform the data and output the data to the transform data bucket. Use the job definition to submit a job. Specify an array job as the job type.
- D. Create an AWS Lambda function to transform the data and output the data to the transform data bucket. Configure an event notification for the S3 bucket. Specify the Lambda function as the destination for the event notification.

---

**62. A company uses Amazon S3 to store highresolution pictures in an S3 bucket. To minimize application changes, the company stores the pictures as the latest version of an S3 object. The company needs to retain only the two most recent versions of the pictures. The company wants to reduce costs. The company has identified the S3 bucket as a large expense. Which solution will reduce the S3 costs with the least operational overhead?**
- A. Use S3 life cycle to delete expired object versions and retain the two most recent versions. ✅
- B. Use an AWS Lambda function to check for older versions and delete all but the two most recent versions.
- C. Use S3 batch operations to delete non-current object versions and retain only the two most recent versions.
- D. Deactivate versioning on the S3 bucket and retain the two most recent versions.

---

**63. A company runs container applications by using Amazon Elastic Kubernetes Service Amazon EKS. The company's workload is not consistent throughout the day. The company wants Amazon EKS to scale in and out according to the workload. Which combination of steps will meet these requirements with the least operational overhead?**
- A. Choose two. A use an AWS Lambda function to resize the EKS cluster.
- B. Use the Kubernetes metric server to activate horizontal pod autoscaling. ✅
- C. Use the Kubernetes cluster autoscaler to manage the number of nodes in the cluster. ✅
- D. Use Amazon API gateway and connect it to Amazon EKS.
- E. Use AWS app mesh to observe network activity.

---

**64. A company collects data from a large number of participants who use wearable devices. The company stores the data in an Amazon DynamoDB table and uses applications to analyze the data. The data workload is constant and predictable. The company wants to stay at or below its forecasted budget for DynamoDB. Which solution will meet these requirements most cost effectively?**
- A. Use provision mode and DynamoDB standard infrequent access. DynamoDB standard IIA reserve capacity for the forecasted workload. B use provision mode specify the read capacity units RCUs and write capacity units WCUs. C use on demand mode. Set the read capacity units RCUs and write capacity units WCUs high enough to accommodate changes in the workload.
- D. Use on demand mode. Specify the read capacity units, RCUs, and write capacity units, WCUs, with reserved capacity.

---

**65. A company hosts a three- tier e-commerce application on a fleet of Amazon EC2 instances. The instances run in an autoscaling group behind an application load balancer ALB. All e-commerce data is stored in an Amazon RDS for Mariab multi-AZDB instance. The company wants to optimize customer session management during transactions. The application must store session data durably. Which solutions will meet these requirements? Choose two.**
- A. Turn on the sticky sessions feature session affinity on the ALB ✅
- B. Use an Amazon DynamoDB table to store customer session information.
- C. Deploy an Amazon Cognto user pool to manage user session information.
- D. Deploy an Amazon Elastic for Reddis cluster to store customer session information. ✅
- E. Use AWS Systems Manager application manager in the application to manage user session information.

---
