# SAA-C03 Real Exam Bank 8 (Q456-Q499)

**1. A company needs to minimize the cost of its 1 Gbit per second AWS Direct Connect connection. The company's average connection utilization is less than 10%. A solutions architect must recommend a solution that will reduce the cost without compromising security. Which solution will meet these requirements?**
- A. Set up a new 1 GB per second direct connect connection. Share the connection with another AWS account. This is an incorrect solution. This does not reduce the cost of the overprovisioned 1 GB per second connection.
- B. set up a new 200 megabits per second direct connect connection in the AWS management console. This is an incorrect solution. It is not possible to provision a dedicated direct connect connection with a capacity of less than 1 GB per second directly from AWS.
- C. Contact an AWS Direct Connect partner to order a 1 Gbit per second connection. Share the connection with another AWS This still involves paying for a 1 Gbit per second connection, which is not cost-effective for the company's usage pattern.
- D. Contact an AWS Direct existing AWS account. ✅

---

**2. A company is developing an application that provides marketing services to stores. The services are based on previous purchases by store customers. The stores upload transaction data to the company through SFTP and the data is processed and analyzed to generate new marketing offers. Some of the files can exceed 200 GB in size. Recently, the company discovered that some of the stores have uploaded files that contain personally identifiable information, PII, that should not have been included. The company wants administrators to be alerted if PII is shared again. The company also wants to automate remediation. What should a solutions architect do to meet these requirements with the least development effort?**
- A. A, use an Amazon S3 bucket as a secure transfer point. Use Amazon Inspector to scan the objects in the bucket. If objects contain PII, trigger an S3 life cycle policy to remove the objects that contain PII.
- B. Use an Amazon S3 bucket Simple Notification Service, Amazon SNS, that contain PII. ✅
- C. Implement custom function. This is an incorrect solution. Building custom algorithms to reliably detect all types of PII would be a massive development effort. This is the opposite of the least development effort requirement, especially when a managed service like Macy exists.
- D. implement custom scanning algorithms in an AWS Lambda function and trigger an S3 life cycle policy. This is an incorrect solution for two reasons. First, it requires a higheffort custom scanning algorithm. Second, a Lambda function cannot trigger an S3 life cycle policy. These policies operate based on the age of an object. Therefore, the correct solution is

---

**3. A company uses a fleet of Amazon EC2 instances to ingest data from on premises data sources. The data is in JSON format and ingestion rates can be as high as 1 megabyte per second. When an EC2 instance is rebooted, the data inflight is lost. The company's data science team wants to query ingested data in near real time. Which solution provides nearrealtime data querying that is scalable with minimal data loss?**
- A. Publish data to Amazon Kinesis data streams. Use Kinesis data analytics to query the data. This is the correct solution. Amazon Kinesis data streams is a fully managed, durable, and scalable service for real-time data ingestion. Data is stored across multiple availability zones, which prevents data loss upon a single instance failure. Amazon Kinesis data analytics is a service designed to run SQL queries on streaming data in near real time directly reading from the Kinesis data stream. This combination meets all requirements. ✅
- B. Publish data to Amazon Kinesis data fire hose with Amazon Redshift to query the data. This is an incorrect solution. Kinesis data fire hose batches data before delivering it to a destination like Redshift. This buffering introduces latency and does not meet the nearrealtime querying requirement as effectively as Kinesis data analytics.
- C. Store ingested data in an EC2 instance store. Publish data Amazon S3 as the destination. Use Amazon Athena to query the data. This is an incorrect solution. Using an EC2 instance store is ephemeral and would make the data loss problem worse as data is lost if the instance stops or fails.
- D. Store ingested data in an Amazon elastic block store Amazon EBS volume. Publish data to Amazon Elastic for Reddus. Subscribe to the Reddus channel to query the data. This is an incorrect solution. Reddus pub/sub is a messaging feature not a query engine. You cannot run analytical queries by subscribing to a Reddis channel. Therefore, the correct solution is a publish data to Amazon analytics to query the data.

---

**4. A company's facility has badge readers at every entrance throughout the building. When badges are scanned, the readers send a message over HTTPS to indicate who attempted to access that particular entrance. A solution's architect must design a system to process these messages from the sensors. The solution must be highly available and the results must be made available for the company's security team to analyze. Which system architecture should the solutions architect recommend?**
- A. Launch an Amazon EC2 instance to serve as the HTTPS endpoint and to process the messages. Configure the EC2 instance to save the results to an Amazon S3 bucket.
- B. Create an HTTPS endpoint in Amazon API gateway. Configure the API gateway endpoint to invoke an AWS Lambda function to process the messages and save the results to an Amazon DynamoDB table. And that wraps up all the questions for today's video. If you found this content helpful, please hit the like button, subscribe to the channel, and share this video with your friends. Let's work together to build a strong learning community. Happy learning. ✅
- C. Use Amazon Route 53 to direct incoming sensor messages to an AWS Lambda Amazon Route 53 is a DNS service. It cannot be used as an HTTPS endpoint to directly receive messages and invoke a Lambda function. You need a service like API gateway or an application load balancer for that.
- D. Create a gateway VPC endpoint for Amazon S3. Configure a sight to-sightVPN. This is an incorrect solution. This architecture is designed for private connectivity from an on- premises network. The problem states the messages are sent over HTTPS implying a public endpoint is needed. This solution also does not include a processing step. Therefore, the correct solution is

---

**5. A company is building an application to transfer data to a product manufacturer. The company has its own identity provider IDP. The company wants the IDP to authenticate application users while the users use the application to transfer data. The company must use applicability statement to AS2 protocol. Which solution will meet these requirements?**
- A. Use AWS data sync to transfer the data. This is an incorrect solution. AWS data sync is a data migration service that uses its own proprietary protocol. It does not support the AS2 protocol. B use Amazon Appflow flows to transfer the data. This is an incorrect solution. Amazon Appflow is for transferring data between SAS applications and AWS services. It does not support the AS2 protocol.
- B. Use Amazon Appflow flows to transfer the data. Create an Amazon Elastic Container Service. Amazon ECS task for IDP authentication.
- C. Use AWS transfer family to transfer the data. Create an AWS Lambda function for IDP authentication. ✅
- D. Use AWS storage gateway to transfer the data. This is an incorrect solution. AWS storage gateway is a hybrid cloud storage service for connecting on premises environments to AWS storage. It does not provide an AS2 endpoint for data exchange. Therefore, the correct solution is

---

**6. A solutions architect is designing a multi-tier application for a company. The application's users upload images from a mobile device. The application generates a thumbnail of each image and returns a message to the user to confirm that the image was uploaded successfully. The thumbnail generation can take up to 60 seconds, but the company wants to provide a faster response time to its users to notify them that the original image was received. The solutions architect must design the application to asynchronously dispatch requests to the different application tiers. What should the solutions architect do to meet these requirements?**
- A. The notification is sent after the long process finishes. not immediately after the upload is received.
- B. Create an AWS step functions workflow. Alert the user when thumbnail generation is complete. This is an incorrect solution for the same reason as option
- C. Create an Amazon simple Q service Amazon SQS message Q. As images are uploaded, place a message on the SQSQ for thumbnail generation. Alert the user through an application message that the image was received. ✅
- D. Create Amazon simple notification service. Amazon SNS notification topics. message the user's mobile app. After thumbnail generation solution. Similar to options A and B, it sends the notification to the user at the end of the long process, failing the requirement for a fast initial response. Therefore, the correct solution is

---

**7. A company's website uses an Amazon EC2 instance store for its catalog of items. The company wants to make sure that the catalog is highly available and that the catalog is stored in a durable location. What should a solutions architect do to meet these requirements?**
- A. Move the catalog to Amazon Elastic for Reddus. This is an incorrect solution. Amazon Elastic is an in-memory caching service. It is not designed to be a primary durable storage location. Data can be lost if the cache cluster is restarted.
- B. Deploy a larger EC2 instance with a larger instance store. This is an incorrect solution. An EC2 instance store is ephemeral temporary storage. The data is lost if the instance is stopped or terminated. Increasing the size does not change its non-durable nature.
- C. Move the catalog from the instant store to Amazon S3 Glacier deep archive. This is an incorrect solution. S3 Glacier deep archive is a long-term archival service. Data stored here is not immediately accessible and can take hours to retrieve, making it completely unsuitable for serving a live website catalog.
- D. Move the catalog to an Amazon elastic file system, Amazon EFS file system. ✅

---

**8. A company sells data sets to customers who do research in artificial intelligence and machine learning, AI or ML. The data sets are large formatted files that are stored in an Amazon S3 bucket in the US East1 region. The company hosts a web application that the customers use to purchase access to a given data set. The web application is deployed on multiple Amazon EC2 instances behind an application load balancer. After a purchase is made, customers receive an S3 signed URL that allows access to the files. The customers are distributed across North America and Europe. The company wants to reduce the cost that is associated with data transfers and wants to maintain or improve performance. What should a solutions architect do to meet these requirements?**
- A. Configure S3 transfer acceleration on the existing S3 bucket. Direct customer requests to the S3 transfer acceleration endpoint. Continue to use S3 signed URLs for access control.
- B. signed URLs for access control. ✅
- C. Set up a second S3 bucket in the EU Central 1 region with S3 cross region replication. This is an incorrect solution. While this would bring the data closer to European users, it is more complex and less cost effective than using a CDN. It would require managing data replication and a separate DNS routing policy like Route 53 latency routing. CloudFront has hundreds of edge locations providing better performance than a two region setup.
- D. Modify the web application to enable streaming of the data sets to end users. This is an incorrect solution. This would make the EC2 application servers a bottleneck as they would have to process and stream all the data for every download. This would degrade performance and increase costs by requiring a larger EC2 fleet. Therefore, the correct solution is

---

**9. A company is migrating its applications and databases to the AWS cloud. The company will use Amazon Elastic Container Service, Amazon ECS, AWS Direct Connect, and Amazon RDS. Which activities will be managed by the company's operational team?**
- A. Choose three.. Management of the Amazon RDS infrastructure layer, operating system, and platforms.
- B. Creation of an Amazon RDSDB instance and configuring the scheduled maintenance window. ✅
- C. Configuration of additional software components on Amazon ECS for monitoring, patch management, log management, and host intrusion detection. ✅
- D. Installation of patches for all minor and major database versions for Amazon RDS.
- E. Ensure the physical security of the Amazon RDS infrastructure in the data center. F. Encryption of the data that moves in transit through direct connect.

---

**10. A company runs an application on Amazon EC2 Linux instances across multiple availability zones. The application needs a storage layer that is highly available and portable operating system interface PIX compliant. The storage layer must provide maximum data durability and must be sharable across the EC2 instances. The data in the storage layer will be accessed frequently for the first 30 days and will be accessed infrequently after that time. Which solution will meet these requirements most cost effectively?**
- A. S3 is not a Pussix compliant file system.
- B. Use the Amazon S3 standard storage class. This is an incorrect solution for the same reason as option
- C. Use the Amazon accessed data to EFS standard infrequent access. EFS standard IIA. ✅
- D. Use the Amazon elastic file system Amazon EFS one zone solution. EFS1 zone stores data in a single availability zone. This does not meet the requirements for high availability and maximum data durability as it is not resilient to the failure of an availability zone. Therefore, the correct solution is

---

**11. ensure that all objects uploaded to an Amazon S3 bucket are encrypted?**
- A. This header deals with object permissions, not encryption at rest.
- B. Update the bucket policy to deny if the put object does not have an S3 XM's ACL header set to private. This is an incorrect solution for the same reason as option
- C. Update the bucket policy to deny if the put object does not have an AWS secure transport header set to true. This is an incorrect solution. The AWS secure transport condition is used to enforce encryption in transit requiring HTTPS. It does not enforce encryption at rest. how the object is stored on disk in S3.
- D. Update the bucket not have an XM serverside encryption header set. ✅

---

**12. A company uses AWS organizations. The company wants to operate some of its AWS accounts with different budgets. The company wants to receive alerts and automatically prevent provisioning of additional resources on AWS accounts when the allocated budget threshold is met during a specific period. Which combination of solutions will meet these requirements? Choose three..**
- A. Use AWS budgets to create a budget. Set the budget amount under the cost and usage report section. This is an incorrect solution. Budgets are created in the AWS budget section of the billing and cost management console, not in the cost and usage report section.
- B. Use AWS budgets to create a accounts. This is a correct solution and the first required step. AWS budgets is the correct service and budgets are created within the billing console. You can scope a budget to specific accounts. ✅
- C. Create an IM user for AWS budgets to run budget actions with the required permissions. This is an incorrect solution. According to security best practices, AWS services should use IM roles, not long-term IM user credentials to perform actions on your behalf.
- D. Create an IM RO for AWS budgets to run budget actions with the required permissions. This is a correct solution and the second required step for AWS budgets to perform an action like applying a policy. It needs permission. This is granted by creating an IM role that the budget service can assume. Add an alert. Add a budget action that appropriate config rule. This is an incorrect solution. An AWS config rule is a detective control used to check for compliance. It cannot be used as a budget action to prevent the provisioning of new resources. appropriate service control policy SCP to prevent provisioning of additional resources. This is a correct solution and the third required step. AWS budgets actions can be configured to apply an IM policy or a service control policy SCP when a budget threshold is exceeded. An SCP is a powerful preventive control that can deny the creation of new resources for an entire account which is the most effective way to meet the requirement. Therefore, the correct solutions are B, D, and F. ✅
- E. Add an alert to notify the company when each account meets its budget threshold. Add a budget action that selects the IM identity created with the appropriate config rule to prevent provisioning of additional resources. F. Add an alert to notify the company when each account meets its budget threshold. Add a budget action that selects the IM identity created with the appropriate service control policy SCP to prevent provisioning of additional resources. This question asks for a complete multi-step solution to automatically enforce a budget by preventing new resource creation once a threshold is reached. This requires creating the budget, granting the budget service permission to act, and defining the specific preventive action. Let's look at each option.

---

**13. A company wants to host a scalable web application on AWS. The application will be accessed by users from different geographic regions of the world. Application users will be able to download and upload unique data up to gigabytes in size. The development team wants a cost-effective solution to minimize upload and download latency and maximize performance. What should a solutions architect do to accomplish this?**
- A. Use Amazon S3 with transfer acceleration to host the application. ✅
- B. Use Amazon S3 with cache control headers to host the application. This is an incorrect solution. Cache control headers are used to instruct browsers or CDNs how to cache content. They do not reduce the network latency of the initial upload or download and they are less effective for unique data that cannot be reused by other users. C use Amazon EC2 with autoscaling and Amazon CloudFront to host the application. This is an incorrect solution. Amazon CloudFront is a content delivery network CDN that is very effective for caching and serving popular non-unique content. However, it provides little benefit for uploading and downloading large unique files as each unique file would result in a cache miss. The core issue of network latency for the transfer itself is better solved by transfer acceleration.
- C. Use Amazon EC2 with autoscaling and Amazon CloudFront to host the application.
- D. Use Amazon EC2 with autoscaling and Amazon Elastic to host the application. This is an incorrect solution. Amazon Elastic is an in-memory cache for application data and database queries. It has no role in accelerating large file transfers between end users and AWS. Therefore, the correct solution is a use Amazon S3 with transfer acceleration to host the application.

---

**14. A company stores several pabytes of data across multiple AWS accounts. The company uses AWS lake formation to manage its data lake. The company's data science team wants to securely share selective data from its accounts with the company's engineering team for analytical purposes. Which solution will meet these requirements with the least operational overhead?**
- A. Eight. Copy the required data to a common account. Create an IM access role in that account. Grant access by specifying a permission policy that includes users from the engineering team accounts as trusted entities.
- B. Use the lake formation permissions grant command in each account where the data is stored. This is an incorrect solution. While this is the basic method for granting permissions in lake formation, it is not the most efficient at scale. It would require an administrator to grant permissions for each individual table to each individual user or role which becomes a large operational burden in a large environment.
- C. Use AWS data exchange to privately publish the engineering team accounts. This is an incorrect solution. AWS data exchange is a service for finding and subscribing to third-party data products. It is not the intended tool for managing internal data sharing within a company's own data lake.
- D. Use lake formation tag based access control to authorize and grant cross account permissions for the required data to the engineering team accounts. ✅

---

**15. A company is developing a new machine learning ML model solution on AWS. The models are developed as independent microservices that fetch approximately 1 GBTE of model data from Amazon S3 at startup and load the data into memory. Users access the models through an asynchronous API. Users can send a request or a batch of requests and specify where the results should be sent. The company provides models to hundreds of users. The usage patterns for the models are irregular. Some models could be unused for days or weeks. Other models could receive batches of thousands of requests at a time. Which design should a solutions architect recommend to meet these requirements?**
- A. Direct the requests from the API to a network load balancer NLB. Deploy the models as AWS Lambda functions. This is an incorrect solution. This describes a synchronous request pattern, but the requirement is for an asynchronous API. Also, AWS Lambda is not ideal for this workload due to the long startup time needed to load the 1 GBTE model which would result in poor performance, cold starts,
- B. Direct the requests from the API to an application load balancer ALB. service, Amazon SQS, Q. This is an incorrect solution because the architecture is illogical. It mixes a synchronous entry point API to ALB with an asynchronous processing model ECS reading from SQS. In a confusing way, the API should send requests directly to the queue.
- C. Direct the requests from the API into an Amazon simple Q service, Amazon SQSQ. Deploy the models as AWS Lambda functions. use AWS autoscaling to increase the number of vCPUs for the Lambda functions. This is an incorrect solution for two reasons. First, as in option A, Lambda is not a good fit for the compute part due to the long initialization time. Second, you cannot use AWS autoscaling to manage the vCPUs of Lambda functions. Lambda scaling is managed automatically by the service.
- D. Direct the requests from the API into an Amazon simple Q service, Amazon SQSQ. Deploy the models as Amazon Elastic Container Service. Amazon ECS services that read from the queue. Enable AWS Autoscaling on Amazon ECS for both the cluster and copies of the service based on the Q size. ✅

---

**16. A company used an Amazon RDS for MySQL DB instance during application testing. Before terminating the DB instance at the end of the test cycle, a solutions architect created two backups. The solutions architect created the first backup by using the MSL dump utility to create a database dump. The solutions architect created the second backup by enabling the final DB snapshot option on RDS termination. The company is now planning for a new test cycle and wants to create a new DB instance from the most recent backup. The company has chosen a MySQL compatible edition of Amazon Aurora to host the DB instance. Which solutions will create the new DB instance?**
- A. Choose two. Import the RDS snapshot directly into Aurora. ✅
- B. Upload the RDS snapshot to Amazon S3. Then import the RDS snapshot into Aurora. This is an incorrect solution. You cannot manually download a native RDS snapshot or upload it to Amazon S3 for restoration. Snapshots are managed within the RDS service itself.
- C. Upload the database dump to Amazon S3. then import the database dump into Aurora. This is a correct solution. A logical backup like a MSL dump file is a valid source for migrating data. A common pattern is to upload this dump file to an S3 bucket, create a new empty Aurora cluster, and then use a client tool like the MySQL client running on an EC2 instance to connect to the new cluster and import the data from the file. D use AWS database migration service AWSDMS This is an incorrect solution. AWSDMS is a service for migrating data from a live running database source to a target. It does not work with snapshot files as a source. E upload the database dump to Amazon S3. then use AWS database This is an incorrect solution for the same reason as option ✅
- D. DMS cannot use a database dump file from S3 as a data source. Therefore, the correct solutions are A and C.

---

**17. A solutions architect is implementing a complex Java application with a MySQL database. The Java application must be deployed on Apache Tomcat and must be highly available. What should the requirements?**
- A. Deploy the application in AWS Lambda. Configure an Amazon API gateway API to connect with the Lambda functions. B deploy the application by using AWS elastic beantock. Configure a load balanced environment and a rolling deployment policy.
- B. Deploy the application by deployment policy. ✅
- C. Migrate the database to Amazon Elastic. This is an in-memory caching service, not a persistent relational database like MySQL. It cannot be used as a replacement for the applications database.
- D. Launch an Amazon EC2 instance. Install a MySQL server on the EC2 instance. Configure the application on the server. This is an incorrect solution. This describes a monolithic architecture where the application and database run on the same server which is a single point of failure and not highly available. It also involves a high degree of manual configuration and management. Therefore, the correct solution is

---

**18. The following IM policy is attached to an IM group. This is the only policy applied to the group. What are the effective IM permissions of this policy for group members?**
- A. Group members are permitted any Amazon EC2 action within the US East1 region. Statements after the allow permission are not applied.
- B. Group members are denied any Amazon EC2 permissions in the US East one region unless they are logged in with multiffactor authentication MFA. This is an incorrect solution. The deny statement is very specific. It only denies the EC2 stop instances and EC2 terminate instances actions. Other EC2 actions like EC2 describe instances are still permitted by the first statement without requiring MFA.
- C. Group members are allowed the EC2 stop instances and EC2 terminate instances permissions for all regions when logged in with multiffactor authentication MFA. This is an incorrect solution. The first statement in the policy explicitly limits all allowed EC2 actions to the US East1 region only. The policy does not grant any permissions in other regions. D group members are allowed the EC2 stop authentication. MFA group members are within the US East1 region. This is the correct solution. The first statement grants permission for all EC2 actions EC2 asterisk but only in the US East1 region. The second statement adds a restriction. It denies stop instances and terminate instances if the user is not authenticated with MFA. Therefore, to stop or terminate instances, a user must be in US East1 and be using MFA. For any other EC2 action like describe instances, only the regional condition from the first statement applies. Group members are allowed the EC2 stop within the US East1 region. ✅

---

**19. A company has an Amazon S3 bucket that contains critical data. The company must protect the data from accidental deletion. Which combination of steps should a solutions architect take to meet these requirements? Choose two.**
- A. Enable versioning on the S3 bucket. B enable MFA delete on the S3 bucket. ✅
- B. Enable MFA delete on the S3 bucket. This is a correct solution. MFA multiffactor authentication. Delete adds an extra layer of security. When enabled, it requires a second factor of authentication, a code from an MFA device for any request to permanently delete an object version or to change the versioning state of the bucket. This works in conjunction with versioning and makes it much harder for an accidental or malicious action to lead to permanent data loss. ✅
- C. Create a bucket policy on the S3 bucket. This is an incorrect solution. While a bucket policy can be used to deny deletion actions for certain users, a privileged user or the root user could still modify or remove the policy. It is not as robust as versioning for recovering from accidental deletions.
- D. Enable default encryption on the S3 bucket. This is an incorrect solution. Encryption protects data at rest from unauthorized access. It does not prevent the data from being deleted.
- E. create a life cycle policy is an incorrect solution. A life cycle policy is used to automate the transition or deletion of objects based on their age. A misconfigured life cycle policy could actually cause accidental deletion, which is the opposite of the desired outcome. Therefore, the correct solutions are A and B.

---

**20. A company wants to give a customer the ability to use on premises Microsoft Active Directory to download files that are stored in Amazon S3. The customer's application uses an SFTP client to download the files. Which solution will meet these requirements with the least operational overhead and no changes to the customer's application?**
- A. Set up AWS transfer family with SFTP for Amazon S3. Configure integrated active directory specific fully managed service designed for this purpose. It provides a managed SFTP endpoint that uses Amazon S3 as the storage backend. It also has a built-in feature to integrate with Microsoft Active Directory as an identity provider, allowing users to authenticate with their existing on premises credentials. This meets all requirements with the least operational overhead and no required changes to the client application. ✅
- B. Setup AWS database with Amazon S3. This is an incorrect solution. AWSDMS is a service for migrating databases, not for providing an SFTP interface or transferring files.
- C. Set up AWS Data Sync to synchronize between the on- premises location and the S3 location. This is an incorrect solution. AWS Data Sync is a data migration service for moving files between locations. It does not provide an SFTP server for clients to connect to and download files from.
- D. Set up a Amazon S3. This is an incorrect solution. This would be a self-managed solution that requires provisioning, configuring, and maintaining an EC2 instance and the SFTP software on it. This has high operational overhead and is not the most efficient solution when a fully managed service like AWS transfer family exists. Therefore, the correct solution is a setup AWS transfer family with SFTP for Amazon S3. Configure integrated active directory authentication.

---

**21. A solutions architect configured a VPC that has a small range of IP addresses. The number of Amazon EC2 instances that are in the VPC is increasing and there is an insufficient number of IP addresses for future workloads. Which solution resolves this issue with the least operational overhead?**
- A. Add an using the new CI. This is the correct solution. Amazon VPC has a built-in feature that allows you to associate secondary IPv4 CI blocks with an existing VPC. This is the most direct and simplest way to add more IP address space. All resources within the VPC in both the original and new CI blocks can communicate with each other by default. This approach has the least operational overhead. ✅
- B. Create a second VPC with additional subnets. Use a peering connection. This is an incorrect solution. This approach is much more complex. It requires creating a new VPC, setting up a VPC peering connection, and managing route tables and security groups in both VPCs. This has significantly more operational overhead than simply adding a CI block to the existing VPC.
- C. Use AWS transit gateway to add a transit gateway and connect a second VPC. This is an incorrect solution. A transit gateway is a powerful hub and spoke networking solution, but it is complete overkill for this simple problem. It would introduce unnecessary complexity, cost, and operational overhead.
- D. Create a second VPC. Create a sight to-sightVPN solution. Using a VPN to connect two VPCs in the same region is a complex, low performance and high overhead solution that is not recommended for this use case. Therefore, the correct solution is a add an additional IPv4 CI block to increase the number of IP addresses and create additional subnets in the VPC. Create new resources in the new subnets by using the new CI.

---

**22. A company has developed a new video game as a web application. The application is in a three- tier architecture in a VPC with Amazon RDS for MySQL in the database layer. Several players will compete concurrently online. The game's developers want to display a top 10 scoreboard in near real time and offer the ability to stop and restore the game while preserving the current scores. meet these requirements?**
- A. set up an Amazon elastic cache for meake cluster to cache the scores for the web application to display. This is an incorrect solution. Mem is a simple key value cache and lacks advanced data structures like sorted sets which are ideal for efficiently managing a leaderboard. More importantly, mem is not persistent. If the cluster restarts, the score data will be lost which violates the requirement to preserve scores.
- B. Set up an Amazon elastic to display. ✅
- C. Place an Amazon CloudFront distribution in front of the web application to cache the scoreboard in a section of the application. This is an incorrect solution. A scoreboard is highly dynamic data that changes frequently. Caching this data with a CDN like CloudFront would be ineffective as the cache would almost always be stale.
- D. Create a read replica on Amazon RDS for MySQL to run queries to compute the scoreboard. This is an incorrect solution. While a read replica can offload the queries, running a sorting query on a large frequently updated table in a relational database is often not fast enough to be considered near real time. An in-memory solution like Reddus with a sorted set is significantly more performant for this use case. Therefore, the correct solution is

---

**23. A company uses AWS organizations with all features enabled and runs multiple Amazon EC2 workloads in the AP Southeast 2 region. The company has a service control policy SCP that prevents any resources from being created in any other region. A security policy requires the company to encrypt all data at rest. An audit discovers that employees have created Amazon Elastic Block Store, Amazon EBS volumes for EC2 instances without encrypting the volumes. The company wants any new EC2 instances that any IM user or root user launches in AP Southeast two to use encrypted EBS volumes. The company wants a solution that will have minimal effect on employees who create EBS volumes. Which combination of steps will meet these requirements. Choose two.**
- A. In the Amazon EC2 console, select the EBS encryption account attribute. This describes the EBS encryption by default feature. While this is a necessary step to make encryption automatic for users, it is a per account setting and can be disabled by a privileged user in the member account. It is part of the solution but lacks the enforcement piece.
- B. Create an IM permission boundary. This is an incorrect solution. IM permission boundaries do not apply to the root user of an account. So they cannot be used to enforce a policy on all users.
- C. Create an SCP. Attach the SCP to the root organizational unit. U define the SCP to deny the EC2. Create volume action when the EC2 encrypted condition equals false. This is a correct solution for the enforcement requirement. A service control policy SCP is a guardrail that applies to all principles in an account including the root user. This policy would prevent any unencrypted EBS volume from being created. thus enforcing the company's security policy. ✅
- D. Update the IM policies for each account. This is an incorrect solution. Managing IM policies in each individual account is not a centralized solution and has high operational overhead. Also, IM policies do not apply to the root user. E in the organization's management account, specify the default EBS volume encryption setting. This is a correct solution for the user experience requirement. This option represents the intent to centrally orchestrate the EBS encryption by default setting across all accounts. When this feature is enabled in an account, new EBS volumes are encrypted automatically without any action required from the user which meets the minimal effect on employees requirement. This works in tandem with the SCP to ensure compliance. Therefore, the correct solutions are C and E.
- E. In the organization's management account, specify the default EBS volume encryption setting. This question asks for a two-part solution to enforce EBS encryption across all accounts in an organization. The solution needs a preventive control to block the creation of unencrypted volumes and a mechanism to make encryption the default behavior to minimize impact on users. Let's look at each option. ✅

---

**24. A company wants to use an Amazon RDS for PostgresQLDB cluster to simplify time- consuming database administrative tasks for production database workloads. The company wants to ensure that its database is highly available and will provide automatic failover support in most scenarios in less than 40 seconds. The company wants to offload reads off of the primary instance and keep costs as low as possible. Which solution will meet these requirements?**
- A. Use an Amazon RDS multiazb instance deployment. Create one read replica and point the read workload to the read replica.
- B. Use an Amazon RDS multi-AZDB cluster deployment. Create two read replicas. multi-AZDB cluster already includes two readable standby instances. Adding separate asynchronously replicated read replicas on top of this would be redundant and not the intended architecture for this feature.
- C. Use an deployment. point the read workload to pair. This is an incorrect solution because it is technically not possible. The secondary instance in a multi-AZDB instance deployment is a passive standby and cannot be used to serve read traffic.
- D. Use an Amazon RDS multi-AZDB cluster deployment. Point the read workload to the reader endpoint. And that wraps up all the questions for today's video. If you found this content helpful, please hit the like button, subscribe to the channel, and share this video with your friends. Let's work together to build a strong learning community. Happy learning. ✅

---

**25. A serverless application uses Amazon API gateway, AWS Lambda, and Amazon DynamoDB. The Lambda function needs permissions to read and write to the Dynamo DB table. Which solution will give the Lambda function access to the DynamoDB table most securely?**
- A. Create an IM user with programmatic access to the Lambda function. Attach a policy to the user that allows read and write access to the Dynamo DB table. Store the access_key ID and secret_access_key parameters as part of the Lambda environment variables. Ensure that other AWS users do not have read and write access to the Lambda function configuration.
- B. Create an IM role that includes Lambda as a trusted service. Attach a policy to the role that allows read and write access to the DynamoDB table. Update the configuration of the Lambda function to use the new role as the execution role. ✅
- C. Create an IM user. Store the access_key parameter store. This is an incorrect solution. While storing credentials in parameter store is more secure than using environment variables, this approach still relies on long-term IM user credentials, which is not the most secure practice. Using an IM role is superior.
- D. Create an IM role that includes DynamoDB as a trusted service. This is an incorrect solution. The trust relationship for a Lambda execution role must be with the Lambda service lambda. amazon.com not with the DynamoDB service. This describes an incorrectly configured role. Therefore, the correct solution is

---

**26. A company wants to share accounting data with an external auditor. The data is stored in an Amazon RDSDB instance that resides in a private subnet. The auditor has its own AWS account and requires its own copy of the database. What is the most secure way for the company to share the database with the auditor?**
- A. Create a red replica of the database. Configure IM standard database authentication to grant the auditor access.
- B. Export the database contents to text files. Create a new IM user for the auditor. This is an incorrect solution. Creating and sharing long-term credentials for an IM user is not a secure best practice. Using native snapshot sharing is more secure and efficient.
- C. Copy a snapshot of the database to an Amazon S3 bucket. This is an incorrect solution for two reasons. First, you cannot directly copy a native RDS snapshot to an S3 bucket as a restorable backup file. Second, it involves creating and sharing IM user keys which is not a secure practice.
- D. Create an encrypted snapshot of the database. Share the snapshot with the auditor. allow access to the AWS key management service AWS KMS encryption key. ✅

---

**27. A company moved its on- premises PostgreSQL database to an Amazon RDS for PostgreSQLDB instance. The company successfully launched a new product. The workload on the database has increased. The company wants to accommodate the larger workload without adding infrastructure. Which solution will meet these requirements most cost-effectively?**
- A. Buy reserved DB instances for the total workload. Make the Amazon RDS for PostgreSQLDB instance larger.
- B. Make the Amazon RDS for PostgresQLDB instance a multi-AZDB instance. ✅
- C. Buy reserved DB instances for the total workload. Add another Amazon RDS for PostgreSQL DB instance. This is an incorrect solution. Adding a second separate database instance would require significant application rearchitecture to work with two databases. The simpler and intended solution is to scale the existing instance.
- D. Make the Amazon RDS for PostgresQLDB instance and on demand DB The instance is likely already on demand. On demand is the most expensive pricing model for a sustained workload. To be cost-effective, the company should use a commitment-based pricing model like reserved instances or savings plans. Therefore, the correct solution is a by reserved DB instances for the total workload. Make the Amazon RDS for PostgreSQL DB instance larger.

---

**28. A company hosts its application in the AWS cloud. The application runs on Amazon EC2 instances behind an elastic load balancer in an autoscaling group and with an Amazon Dynamo DB table. The company wants to ensure the application can be made available in another AWS region with minimal downtime. What should a solutions architect do to meet these requirements with the least amount of downtime?**
- A. Create an autoscaling group and a load balancer in the disaster recovery region. Configure the Dynamo DB table as a global table. balancer. This is the correct solution. It describes a robust warm standby architecture. The application tier autoscaling group and load balancer is pre-provisioned in the DR region. DynamoDB global tables provide a fully managed multi-active database with low latency replication ensuring the data is upto-date. Configure DNS failover implies using the native Amazon Route 53 health checks and failover routing policies which is the standard automated way to redirect traffic in a disaster. ✅
- B. Launching the application tier on demand is too slow to meet the minimal downtime requirement.
- C. to be launched when needed. This is an incorrect solution for the same reason as option
- D. Create an autoscaling group and load balancer. Create an Amazon CloudWatch alarm to trigger an AWS Lambda function that updates Amazon Route 53. This is an customuilt failover mechanism. While it could work, it has more operational overhead and is more complex to manage than using the built-in fully managed health check and DNS failover capabilities of Amazon Route 53. Therefore, the correct solution is a create an autoscaling group and a load balancer in the disaster recovery region. Configure the DynamoDB table as a global table. Configure DNS failover to point to the new disaster recovery regions load balancer.

---

**29. A company runs a highly available image processing application on Amazon EC2 instances in a single VPC. The EC2 instances run inside several subnets across multiple availability zones. The EC2 instances do not communicate with each other. However, the EC2 instances download images from Amazon S3 and upload images to Amazon S3 through a single NAT gateway. The company is concerned about data transfer charges. What is the most cost-effective way for the company to avoid regional data transfer charges?**
- A. Launch the NAT gateway in each availability zone.
- B. ANAT instance is a self-managed solution with higher operational overhead. While it doesn't have a per GB processing fee, traffic would still incur data transfer costs as it leaves the VPC for the public S3 endpoint.
- C. Deploy a gateway VPC endpoint for Amazon S3. ✅
- D. Provision an EC2 dedicated host to run the EC2 instances. This is an incorrect solution. An EC2 dedicated host is a physical server for your instances. This is a compute tenency option and has no effect on network routing or data transfer charges to Amazon S3. Therefore, the correct solution is

---

**30. A company uses high block storage capacity to runs its workloads on premises. The company's daily peak input and output transactions per second are not more than 15,000 IOPS. The company wants to migrate the workloads to Amazon EC2 and to provision disk performance independent of storage capacity. Which Amazon Elastic Block Store, Amazon EBS volume type will meet these requirements most cost effectively?**
- A. GP2 volume type, B IO2 volume type,
- B. IO2 volume type. This is an incorrect solution. IIO2 is a provisioned IOPS volume type. While it does allow you to provision IOPS independently of size and can easily meet the 15,000 IOPS requirement, it is the highest performance and most expensive EBS volume type since a cheaper option exists that also meets the requirements. This is not the most cost-effective choice.
- C. GP3 volume type. This is the correct solution. The GP3 volume type is the latest generation of generalpurpose SSD volumes. This key feature is that it allows you to provision IOPS and throughput independently of storage size. It can provide up to 16,000 IOPS which meets the 15,000 IOPS requirement. Crucially, GP3 is more cost effective than the provisioned IOPS. IO1/ IO2 volume types for this level of performance.
- D. IO1 volume type. This is an incorrect solution. IO1 is the previous generation of provisioned IOPS volumes. Like IO2, it is more expensive than GP3 and therefore not the most cost-effective choice for a 15,000 IOPS workload. GP3 volume type. ✅

---

**31. A company operates an e-commerce website on Amazon EC2 instances behind an application load balancer ALB in an autoscaling group. The site is experiencing performance issues related to a high request rate from illegitimate external systems with changing IP addresses. The security team is worried about potential DOS attacks against the website. The company must block the illegitimate incoming requests in a way that has a minimal impact on legitimate users. What should a solutions architect recommend?**
- A. Deploy Amazon Inspector and associated with the ALB. This is an incorrect solution. Amazon Inspector is a vulnerability management service that scans workloads for software vulnerabilities. It is not a firewall and cannot be associated with an ALB to block live traffic.
- B. Deploy AWS WAF rate limiting rule. ✅
- C. Deploy rules to the network ACL associated with the ALB to block the incoming traffic. This is an incorrect solution. While network ACL can block IP addresses, this is not a scalable solution for an attack that uses a large number of changing IP addresses. It would require constant manual updates and would be ineffective.
- D. Deploy Amazon Guard Duty and enable rate Guard Duty. This is an incorrect solution. Amazon Guard Duty is a threat detection service that alerts on suspicious activity. It does not block traffic. Furthermore, rate limiting protection is a feature of AWS WAF, not guard duty. Therefore, the correct solution is

---

**32. A manufacturing company has machine sensors that upload CSV files to an Amazon S3 bucket. These CSV files must be converted into images and must be made available as soon as possible for the automatic generation of graphical reports. The images become irrelevant after one month, but the CSV files must be kept to train machine learning ML models twice a year. The ML trainings and audits are planned weeks in advance. Which combination of steps will meet these requirements most cost effectively?**
- A. Choose two. launch an Amazon EC2 spot instance that downloads the CSV files every hour, generates the image files, and uploads the images to the S3 bucket.
- B. Design an AWS Lambda function that converts the CSV files into images. Invoke the lambda function when a CSV file is uploaded. This is a correct solution for the processing part. This describes a serverless eventdriven architecture. Using an S3 event to trigger a Lambda function is the most efficient way to process the files as soon as they are uploaded. ✅
- C. Create S3 life cycle rules. Transition the CSV files from S3 standard to S3 Glacier one day after they are uploaded. expire the image files after 30 days. This is a correct solution for the life cycle management part. The images are temporary and can be deleted after 30 days expire. The CSV files are needed infrequently for planned ML training. So transitioning them to a lowcost archival storage like S3 Glacier is the most cost effective approach. The retrieval time from Glacier is acceptable since the trainings are planned weeks in advance. ✅
- D. Create S3 life cycle rules. Transition the CSV files from S3 standard to S3 One Zone infrequent access. S3 One Zone IIA. This is an incorrect solution. S3 One Zone IIA is not as cost-effective for long-term rarely accessed archival data as S3 Glacier. It is also not resilient to the loss of an availability zone which is risky for important training data.
- E. Create S3 files from S3 standard to S3 standard infrequent access S3 standard IIA. Keep the image files in reduced redundancy storage RS. This is an incorrect solution. S3 standard IIA is not the cheapest option for archival. Also, RS is a legacy storage class that is no longer recommended. The requirement is to delete the images not keep them. Therefore, the correct solutions are B and C.

---

**33. A solutions architect wants to use the following JSON text as an identity based policy to grant specific permissions. Which IM principles can the solutions architect attach this policy to?**
- A. Choose two. role, B group, C organization, ✅
- C. Organization. This is an incorrect solution. You do not attach identity based policies to an AWS organization. Organizations use a different type of policy called a service control policy SCP to set permission guardrails for member accounts.
- D. Amazon Elastic Container Service, Amazon ECS resource. This is an incorrect solution. An ECS resource like a cluster or service is a resource, not an IM principle. You cannot attach an identity based policy directly to it.
- E. Amazon EC2 resource. This is an incorrect solution. Similar to an ECS resource, an EC2 instance is a resource, not an IM principle. You grant permissions to an EC2 instance by attaching an IM role to it, not by attaching a policy directly. Therefore, the correct solutions are A and B.

---

**34. A company needs to migrate a MySQL database from its on- premises data center to AWS within 2 weeks. The database is 20 terabytes in size. The company wants to complete the migration with minimal downtime. Which solution will migrate the database most cost-effectively?**
- A. Order an AWS Snowball Edge Storage Optimized device. Use AWS database migration service AWSDMS with AWS schema conversion tool AWS SCT to migrate the database with replication of ongoing changes. Send the Snowball Edge device to AWS to finish the migration and continue the ongoing replication. ✅
- B. Order an AWS snowmobile vehicle. This is an incorrect solution. AWS snowmobile is a service for exabyte scale data transfer. Thousands of terabytes. Using it for only 20 terabytes would be extreme overkill and not cost effective.
- C. Order an AWS Snowball Edge compute optimized with GPU device. This is an incorrect solution. A compute optimized Snowball device is designed for edge computing workloads. For a simple large data transfer, the storage optimized device is the correct and more cost-effective choice.
- D. Order a 1 GBTE dedicated AWS Direct Connect connection. This is an incorrect solution. Provisioning a new AWS Direct Connect connection typically takes several weeks or even months, which would not meet the two-week deadline. It is also a very expensive option for a one-time migration compared to using a Snowball device. Therefore, the correct solution is a order an AWS Snowball edge storage optimized device. Use AWS database migration service AWS DMS with AWS schema conversion tool. AWSC SCT to migrate the database with replication of ongoing changes. Send the Snowball Edge device to AWS to finish the migration and continue the ongoing replication.

---

**35. An e-commerce company wants to use machine learning ML algorithms to build and train models. The company will use the models to visualize complex scenarios and to detect trends in customer data. The architecture team wants to integrate its ML models with a reporting platform to analyze the augmented data and use the data directly in its business intelligence dashboards. Which solution will meet these requirements with the least operational overhead?**
- A. Use AWS Glue to create an ML transform to build and train models. Use Amazon open search service to visualize the data. This is an incorrect solution. AWS Glue ML transforms are primarily for data preparation tasks like finding matching records, not for building and training custom ML models for trend detection. Amazon open search service is a search and analytics engine, not a dedicated business intelligence dashboarding service.
- B. Use Amazon SageMaker to build and train models. Use Amazon Quicksite to visualize the data. ✅
- C. Use a pre-built ML Amazon machine image AMI from the AWS marketplace to build and train models. This is an incorrect solution. Using an AMI on an EC2 instance is a self-managed approach that requires managing the underlying server. This has high operational overhead compared to a fully managed service like SageMaker.
- D. Use Amazon Quicksite to build and train models by using calculated fields. This is an incorrect solution. While Quicksite has some built-in ML capabilities for insights, it is a BI visualization tool, not a platform for building and training custom ML models from scratch. Therefore, the correct solution is

---

**36. A company needs to store data from its healthcare application. The application's data frequently changes. A new regulation requires audit access at all levels of the stored data. The company hosts the application on an on premises infrastructure that is running out of storage capacity. A solution's architect must securely migrate the existing data to AWS while satisfying the new regulation. Which solution will meet these requirements?**
- A. Use AWS data sync to move the existing data to Amazon S3. Use AWS Cloud Trail to log data events. ✅
- B. Use AWS snow cone to move the existing data to Amazon S3. Use AWS cloudt trail to log management events. This is an incorrect solution. AWS snow cone is an offline transfer method which is not ideal for data that frequently changes. More importantly, logging only management events is not sufficient. It does not track object level access as required.
- C. Use Amazon S3 transfer acceleration to move the existing data to Amazon S3. Use AWS cloud trail to log data events. This is an incorrect solution. S3 transfer acceleration is a feature to speed up transfers, not a fullfeatured migration service. AWS data sync is a more robust and managed solution that includes features like scheduling, monitoring, and data validation.
- D. Use AWS storage gateway to move the existing data to Amazon S3. use AWS cloud trail to log management events. This is an incorrect solution for two reasons. First, AWS storage gateway is a hybrid storage solution, not a migration service. Second, logging only management events is insufficient for the auditing requirement. Therefore, the correct solution is a use AWS data events.

---

**37. A company uses AWS organizations to run workloads within multiple AWS accounts. The company needs to design a solution that will prevent the modification of cost usage tags. Which solution will meet these requirements?**
- A. Create a custom AWS config rule to prevent tag modification except by authorized principles.
- B. Create a custom trail in AWS Cloud Trail to prevent tag modification. This is an incorrect solution. AWS Cloud Trail is an auditing service that records API calls. It logs actions but does not have the ability to prevent them.
- C. Create a service control policy SCP to prevent tag modification except by authorized principles. This is the correct solution. Service control policies SCPs are the specific feature within AWS organizations designed to be a preventive guardrail. An SCP can be created with a deny statement for specific tagging actions. Eg create tags, delete tags. This policy can be applied across all accounts in an organization and can include a condition to exempt certain authorized users or roles, thus meeting all requirements. ✅
- D. Create custom Amazon CloudWatch logs to prevent tag modification. This is an incorrect solution. Amazon CloudWatch is a monitoring and logging service. It cannot be used to prevent actions from being performed in an AWS account. Create a service control policy SCP to authorized principles.

---

**38. A company runs a highly available SFTP service. The SFTP service uses two Amazon EC2 instances that run with elastic IP addresses to accept traffic from trusted IP sources on the internet. The SFTP service is backed by shared storage that is attached to the instances. User accounts are created and managed as Linux users in the SFTP servers. The company wants a serverless option that provides high IOPS performance and highly configurable security. The company also wants to maintain control over user permissions. requirements?**
- A. Attach the EBS volume to the SFTP service endpoint. This is an incorrect solution. AWS transfer family does not support Amazon EBS as a storage backend. The supported backends are Amazon S3 and Amazon EFS.
- B. Create an encrypted Amazon Elastic file system. Amazon EFS volume. Create allows only trusted IP addresses. This is the correct solution. It uses AWS transfer family which is serverless. For the back end, it uses Amazon EFS which is a high performance file system that can provide high IOPS. It uses an internet-facing VPC endpoint which is highly secure and configurable because you can attach a security group to it to precisely control access from trusted IP sources. EFS also supports PESIX permissions which allows the company to ✅
- C. Create an Amazon S3 bucket. Create an public endpoint. This is an incorrect solution. While S3 is a valid backend, Amazon EFS is a better fit for the high IOPS performance requirement in the context of a file system. More importantly, the security for a public endpoint is limited to IP address whitelisting whereas a VPC endpoint as an option B uses security groups which are a more robust and configurable security control.
- D. Create an Amazon S3 bucket. Create an AWS transfer family SFTP service with a VPC endpoint that has internal access in a private subnet. This is an incorrect solution. An endpoint with internal access can only be accessed from within the VPC. The requirement is to accept traffic from trusted IP sources on the internet which requires an internet-facing endpoint. Create an encrypted Amazon elastic file system, Amazon EFS volume. Create an AWS service.

---

**39. A company runs a custom application on Amazon EC2 on demand instances. The application has front-end nodes that need to run 24 hours a day, 7 days a week, and backend nodes that need to run only for a short time based on workload. The number of back-end nodes varies during the day. The company needs to scale out and scale in more instances based on workload. Which solution will meet these requirements most cost effectively?**
- A. Use reserved instances for the front-end nodes. Use AWS Fargate for the backend nodes.
- B. Use reserved instances for the front-end nodes. Use spot instances for the backend nodes. This is the correct solution for the front-end nodes that run 24/7. Reserved instances provide a significant discount for the predictable long-term usage, making them the most cost-effective choice for the back-end nodes that run for short variable periods and can be scaled in and out. Spot instances offer the deepest discounts up to 90% and are ideal for transient fault tolerant workloads. This combination perfectly matches the most cost-effective pricing model to each workload.
- C. Use spot instances for the front-end nodes. Use reserved instances for the backend nodes. This is an incorrect solution. This reverses the correct models. Using spot instances for the front end, which needs to be available 24/7, is risky due to potential interruptions. Using reserved instances for the short-lived back-end nodes, is not cost-effective as you would pay for them even when they are not running. ✅
- D. Use spot instances for the backend nodes. This is an incorrect solution for two reasons. First, spot instances are not suitable for the 24/7 front end. Second, Fargate is for containers, not EC2 instances. backend nodes.

---

**40. A company has an on- premises application that generates a large amount of time-sensitive data that is backed up to Amazon S3. The application has grown and there are user complaints about internet bandwidth limitations. A solution's architect needs to design a long-term solution that allows for both timely backups to Amazon S3 and with minimal impact on internet connectivity for internal users. Which solution meets these requirements?**
- A. Establish AWSVPN connections and proxy all traffic through a VPC gateway endpoint. This is an incorrect solution. A VPN connection runs over the existing public internet link. It would still consume the shared internet bandwidth and would not solve the problem of impacting internal users.
- B. Establish a new AWS direct connect through this new connection. ✅
- C. Order daily AWS Snowball devices. load the data onto the Snowball devices and return the devices to AWS each day. This is an incorrect solution. AWS Snowball is a service for offline data migration. Using it for daily ongoing backups would be operationally infeasible and is not a timely solution for data that needs to be backed up regularly.
- D. Submit a support ticket through the AWS management console. Request the removal This is an incorrect solution. The bottleneck is the company's internet connection, not an Amazon S3 service limit. S3 is highly scalable and its limits are not the cause of this problem. Therefore, the correct solution is

---

**41. A company runs multiple Windows workloads on AWS. The company's employees use Windows file shares that are hosted on two Amazon EC2 instances. The file shares synchronize data between themselves and maintain duplicate copies. The company wants a highly available and durable storage solution that preserves how users currently access the files. What should a solutions architect do to meet these Migrate all the data to Amazon S3.**
- A. Set up IM authentication for users to access files. ✅
- B. Set up an Amazon S3 file gateway. Mount the S3 file gateway on the existing EC2 instances. This is an incorrect solution. An S3 file gateway is a hybrid cloud appliance for connecting on premises servers to Amazon S3. It is not the correct solution for a fully cloudnative architecture where the clients are also EC2 instances.
- C. Extend the fileshare environment to Amazon FSX for Windows File Server with a multi-AZ configuration. Migrate all the data to FSX for Windows File Server. This is the correct solution. Amazon FSX for Windows File Server is the specific fully managed service that provides a native Windows file system using the SMB protocol. A multi-AZ configuration makes it highly available and durable across different availability zones. This allows the company to replace its complex self-managed EC2 setup with a single managed file share that users can access in the exact same way as before.
- D. Extend the file share environment to Amazon elastic file system Amazon EFS with a multi-AZ configuration. Migrate all the data to Amazon EFS. This is an incorrect solution. Amazon EFS is a file system that uses the NFS protocol which is native to Linux. For Windows workloads that require a Windows file share, FSX for Windows file server is the appropriate native service.

---

**42. A company wants to use the AWS cloud to improve its on premises disaster recovery DR configuration. The company's core production business application uses Microsoft SQL Server Standard which runs on a virtual machine VM. The application has a recovery point objective RPO of 30 seconds or fewer and a recovery time objective RTO of 60 minutes. The DR solution needs to minimize costs wherever possible. Which solution will meet these requirements?**
- A. configure a multi-sight active/active setup using Microsoft SQL Server Enterprise with always on availability groups. This is an incorrect solution. This would require upgrading the database from SQL Server Standard to the much more expensive enterprise edition which violates the minimize costs requirement.
- B. Configure a warm standby to use change data capture CDC. ✅
- C. Use AWS elastic disaster recovery configured to replicate disk changes to AWS as a pilot light.
- D. Use thirdparty backup software to capture backups every night. store a secondary set of backups in Amazon S3. This is an incorrect solution. A nightly backup would result in an RPO of up to 24 hours, which far exceeds the 30-cond RPO requirement. Therefore, the correct solution is

---

**43. A global video streaming company uses Amazon CloudFront as a content distribution network CDN. The company wants to roll out content in a phased manner across multiple countries. The company needs to ensure that viewers who are outside the countries to which the company rolls out content are not able to view the content. Which solution will meet these requirements. Add geographic restrictions to the content in CloudFront by using an allow list.**
- A. Set up a custom error message.
- B. Signed URLs control access based on time and a valid signature, not on the user's country. Therefore, the correct solution is a add geographic restrictions to the ✅
- C. Encrypt the data for the content that the company distributes. This is an incorrect solution. Encryption protects the content itself from being read if it is intercepted or stolen. It does not prevent a user from accessing or downloading the content from the CloudFront distribution.
- D. Create a new URL for restricted content. Set up a URLs. This is an incorrect solution for the same reason as option

---

**44. A company wants to provide data scientists with near real-time readonly access to the company's production Amazon RDS for PostgreSQL database. The database is currently configured as a single a database. The data scientists use complex queries that will not affect the production database. The company needs a solution that is highly available. Which solution will effectively?**
- A. A scale the existing production database in a maintenance window to provide enough power for the data scientists.
- B. Change the setup from a instance. This is an incorrect solution because it is technically not possible. The secondary standby instance in a standard multi-AZ instance deployment is passive and cannot be used to serve read traffic.
- C. Change the setup from a replicas for the data scientists. This is an incorrect solution. While this architecture would work, it is not the most cost effective. It would require paying for four instances in total. the primary, the passive standby for multi-AZ and two separate read replicas. D changed the setup from a single A to a readable standby instances. Provide read is the correct solution. The RDS multi-AZ cluster deployment is a specific newer option that provides both high availability and read scaling in one configuration. It consists of a primary writer instance and two readable standby instances across three availability zones. This meets the high availability requirement. The data scientists can connect to the managed reader endpoint which directs their queries to the standby instances thus isolating the read workload from the production writer. This is the most cost-effective solution because the standby instances serve the dual purpose of being failover targets and read replicas. Therefore, the correct solution is
- D. Change the setup from a single A to a multi-AZ cluster deployment with two readable standby instances. Provide read endpoints to the data scientists. And that wraps up all the questions for today's video. If you found this content helpful, please hit the like button, subscribe to the channel, and share this video with your friends. Let's work together to build a strong learning community. Happy learning. ✅

---
