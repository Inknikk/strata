# SAA-C03 Debian Course Bank 1 (Q1-Q65)

**1. A company hosts its application on AWS. The company uses Amazon Cognito to manage users. When users log into the application, the application fetches required data from Amazon DynamoDB by using a REST API that is hosted in Amazon API gateway. The company wants an AWS managed solution that will control access to the REST API to reduce development efforts. Which solution will meet these requirements with the least operational overhead? A. Configure an AWS Lambda function to be an authorizer in API gateway to validate which user made the request. B. For each user, create and assign an API key that must be sent with each request. Validate the key by using an AWS Lambda function. C. Send the user's email address in the header with every request. Invoke an AWS Lambda function to validate that the user with that email address has proper access. D. Configure an Amazon Cognito user pull authorizer in API gateway to allow Amazon Cognito to validate each request.**
- A. Option A
- B. For each user, create and assign an API key that must be sent with each request. Validate the key by using an AWS
- C. Send the user's email address in the header with every request. Invoke an AWS
- D. Configure an Amazon Cognito user pool authorizer in API gateway to allow Amazon Cognito to validate each request. API gateway natively integrates with Amazon Cognito user pools. When a user authenticates through Cognito, they receive a JWT token. API gateway can automatically validate this token using a Cognito user pool authorizer without requiring custom cod ✅

---

**2. A company is developing a marketing communication service that targets mobile app users. The company needs to send confirmation messages with SMS to its users. The users must be able to reply to the SMS messages. The company must store the responses for a year for analysis. What should a solutions architect do to meet these requirements? A. Create an Amazon Connect contact flow to send the SMS messages. Use AWS Lambda to process the responses. B. Build an Amazon Pinpoint journey. Configure Amazon Pinpoint to send events to an Amazon Kinesis data stream for analysis and archiving. C. Use Amazon simple Q service to distribute the SMS messages. Use AWS Lambda to process the responses. D. Create an Amazon SNS FIFO topic. Subscribe an Amazon Kinesis data stream to the SNS topic for analysis and archiving.**
- A. Option A
- B. Build an Amazon Pinpoint journey. Configure Amazon Pinpoint to send events to an Amazon Kinesis data stream for analysis and archiving. Amazon Pinpoint is purpose-built for marketing communications across channels, including SMS. It supports two-way SMS, allowing users to reply to messages. Pinpoint can capture inbound and outbound message events and stream them to Amazon Kinesis for processing, analytics, and long-term storag ✅
- C. Use Amazon SQS to distribute the SMS messages. Use AWS
- D. Create an Amazon SNS FIFO topic. Subscribe an Amazon Kinesis data stream to the SNS topic for analysis and archiving. Amazon SNS can send SMS messages, but it does not natively support advanced marketing features, journeys, audience segmentation, or built-in inbound SMS handling at the same level as Pinpoint. Building reply handling and analytics around SNS would require additional custom components increasing operational effort.

---

**3. A company owns an unsynchronous API that is used to ingest user requests and based on the request type dispatch requests to the appropriate micros service for processing. The company is using Amazon API gateway to deploy the API front end and an AWS Lambda function that invokes Amazon DynamoDB to store user requests before dispatching them to the processing microservices. The company provisioned as much DynamoDB throughput as his budget allows, but the company is still experiencing availability issues and is losing user requests. What should a solutions architect do to address this issue without impacting existing users? A add throttling on the API gateway with serverside throttling limits. B use DynamoDB accelerator and Lambda to buffer rights to DynamoDB. C. Create a secondary index in DynamoDB for the table with the user requests. D. Use the Amazon SQSQ and Lambda to buffer rights to DynamoDB.**
- A. Option A
- B. Use DynamoDB accelerator and lambda to buffer rights to DynamoDB. DEAX improves read performance by caching read requests. It does not improve right throughput and does not buffer write operations.
- C. Create a secondary index in DynamoDB for the table with the user requests. A secondary index does not increase base table write capacity. In fact, it increases right consumption because rightites must also propagate to the index worsening the problem.
- D. Use the Amazon SQSQ and ✅

---

**4. A solutions architect is designing the architecture of a new application being deployed to the AWS cloud. The application will run on Amazon EC2 on demand instances and will automatically scale across multiple availability zones. The EC2 instances will scale up and down frequently throughout the day and ALB will handle the load distribution. The architecture needs to support distributed session data management. The company is willing to make changes to code if needed. What should the solutions architect do to ensure that the architecture supports distributed session data management? A use Amazon Elastic Cache to manage and store session data. B use session affinity of the ALB to manage session data. C. Use session manager from AWS systems manager to manage the session. D. Use the get session token API operation in AWS security token service to manage the session.**
- A. Use Amazon elastic cache to manage and store session dat ✅
- B. Use session affinity sticky sessions of the ALB to manage session data. Sticky sessions bind a user to a specific instance. This does not provide distributed session management. If the instance scales in or fails, the session is lost.
- C. Use session manager from AWS systems manager to manage the session. Session manager is used for secure administrative access to EC2 instances. It has no role in application session state management.
- D. Use the get session token API operation in AWS STS to manage the session. STS tokens provide temporary AWS credentials for authentication and authorization. They are unrelated to application level user session data storage.

---

**5. A company hosts multiple production applications. One of the applications consists of resources from Amazon EC2, AWS Lambda, Amazon RDS, Amazon Simple Notification Service, and Amazon SQS across multiple AWS regions. All company resources are tagged with a type name of application and a value that corresponds to each application. A solutions architect must provide the quickest solution for identifying all of the tacked components. Which solution meets these requirements? A. Use AWS cloud trail to generate a list of resources with the application tag. B. Use the AWS CLI to query each service across all regions to report the tagged components. C. Run a query in Amazon CloudWatch logs insights to report on the components with the application tag. D. Run a query with the AWS resource groups tag editor to report on the resources globally with the application tag.**
- A. Use AWS cloud trail to generate a list of resources with the application tag. Cloud trail records API activity not an inventory of resources by tag. It would require parsing historical events and would not provide a reliable current state list of tagged resources.
- B. Use the AWS CLI to query each service across all regions to report the tagged components. This would require custom scripts to iterate through services and regions. It increases operational effort and is not the quickest solution.
- C. Run a query in Amazon CloudWatch Locks Insights to report on the components with the application tag. CloudWatch logs insights analyzes log data. It does not provide a direct mechanism to inventory resources based on tax across services and regions.
- D. Run a query with the AWS resource groups tag editor to report on the resources globally with the application tag. AWS resource groups tag editor is designed specifically to search, filter, and manage AWS resources by tags across multiple services and regions. It provides a centralized and fast way to identify all resources that share a specific tag key and value such as application. ✅

---

**6. A company needs to export its database once a day to Amazon S3 for other teams to access. The exported object size varies between 2GB and 5GB. The S3 access pattern for the data is variable and changes rapidly. The data must be immediately available and must remain accessible for up to 3 months. The company needs the most cost-effective solution that will not increase retrieval time. Which S3 storage class should the company use to meet these requirements? A. S3 intelligent taring. B. S3 Glacier instant retrieval. C. S3 standard. D. S3 standard infrequent access.**
- A. S3 intelligent tiering. S3 intelligent tiering is designed for data with unpredictable or rapidly changing access patterns. It automatically moves objects between frequent and infrequent access tiers based on usage, optimizing cost without performance impact. Objects remain immediately available with no retrieval latency. Since the data must be accessible instantly and retained for up to three months, intelligent taring provides the most cost-effective solution without increasing retrieval tim ✅
- B. S3 Glacier instant retrieval. Although it provides millisecond retrieval, it is intended for archive data accessed rarely. It has a 90-day minimum storage duration and retrieval charges. With variable access patterns, retrieval costs could increase, making it less cost-effective.
- C. S3 standard. S3 standard provides immediate access but is optimized for frequently access data. If access becomes infrequent during the three-month period, costs will be higher compared to intelligent tiering.
- D. S3 standard infrequent access. S3 standard IIA. Standard IIA is suitable for infrequently accessed data but charges retrieval fees because the access pattern is favorable and changes rapidly. Retrieval costs could increase making it less optimal than intelligent taring.

---

**7. A company is developing a new mobile app. The company must implement proper traffic filtering to protect its ALB against common application level attacks such as cross-sight scripting or SQL injection. The company has minimal infrastructure and operational staff. The company needs to reduce its share of the responsibility in managing, updating, and securing servers for its AWS environment. What should a solutions architect recommend to meet these requirements? A configure AWS WAF rules and associate them with the ALB. B deploy the application using Amazon S3 with the public hosting enabled. C. Deploy AWS Shield Advanced and add the ALB as a protected resource. D. Create a new ALB that directs traffic to an Amazon EC2 instance running a thirdparty firewall, which then passes the traffic to the current ALB.**
- A. Configure AWS WAF rules and associate them with the AL ✅
- B. deploy the application using Amazon S3 with public hosting enabled. This does not address application layer attack protection for the ALB.
- C. Deploy AWS Shield Advanced and add the ALB as a protected resource. AWS Shield Advanced protects primarily against DOS attacks at the network and transport layers. It does not provide application layer filtering for threats such as SQL injection or cross-sight scripting.
- D. Create a new ALB that directs traffic to an Amazon EC2 instance running a third-party firewall which then passes the traffic to the current ALB.

---

**8. A company has 700TB of backup data stored in NAS in its data center. This backup data needs to be accessible for infrequent regulatory requests and must be retained 7 years. The company has decided to migrate this backup data from its data center to AWS. The migration must be complete within one month. The company has 500 megabytes per second of dedicated bandwidth on its public internet connection available for data transfer. What should a solutions architect do to migrate and store the data at the lowest cost? A. Order AWS snowball devices to transfer the data. Use a life cycle policy to transition the files to Amazon S3 Glacier deep archive. B. Deploy a VPN connection between the data center and Amazon VPC. Use the AWS CLI to copy the data from on premises to Amazon S3 Glacier. C. Provision a 500 megabytes per second AWS direct connect connection and transfer the data to Amazon S3. Use a life cycle policy to transition the files to Amazon S3 Glacier deep archive. D. Use AWS data sync to transfer the data and deploy a data sync agent on premises. Use the data sync task to copy files from the on premises NAS storage to Amazon S3 Glacier.**
- A. Order AWS Snowball devices to transfer the dat ✅
- B. Deploy a VPN connection between the data center and Amazon VPC. Use the AWS CLI to copy the data from on premises to Amazon S3 Glacier. A VPN over a 500 megabytes per second public internet link cannot transfer 700TB within 1 month. Additionally, S3 Glacier is not designed for direct frequent write operations in large migrations compared to using S3 standard with life cycle transitions.
- C. Provision a 500 megabytes per second AWS Direct Connect connection and transfer the data to Amazon S3. Use a life cycle policy to transition the files to Amazon S3 Glacier deep archive. Direct connect at 500 megabytes per second still cannot transfer 700 TB within 1 month.
- D. Use AWS data sync to transfer the data and deploy a data sync agent on premises. Use the data sync task to copy files from the on premises NAS storage to Amazon S3 Glacier. Data sync still relies on the available 500 megabytes per second bandwidth. It cannot overcome the physical transfer limitation. So the migration will not complete within the required time frame.

---

**9. A solutions architect is designing a new API using Amazon API gateway that will receive requests from users. The volume of requests is highly variable. Several hours can pass without receiving a single request. The data processing will take place asynchronously, but should be completed within a few seconds after a request is made. Which compute service should the solutions architect have the API invoke to deliver the requirements at the lowest cost? A an AWS glue job. B an AWS Lambda function. C. A containerized service hosted in Amazon EKS. D a containerized service hosted in Amazon ECS with Amazon EC2.**
- A. Option A
- B. and AWS ✅
- C. a containerized service hosted in Amazon EKS. EKS requires running worker nodes continuously resulting in compute costs even during idle periods.
- D. Option D

---

**10. A company runs an application on a group of Amazon Linux EC2 instances. For compliance reasons, the company must retain all application lock files for 7 years. The lock files will be analyzed by a reporting tool that must be able to access all the files concurrently. Which storage solution meets these requirements most cost- effectively? A. Amazon EBS. B. Amazon EFS. C. Amazon EC2 instance store. D. Amazon S3.**
- A. Option A
- B. Amazon EFS. EFS supports concurrent access but is significantly more expensive than S3 for long-term storage, especially over a 7-year retention period.
- C. Amazon EC2 instance store. Instance store is ephemeral storage that is lost when the instance stops or terminates. It does not meet durability or long-term retention requirements.
- D. Amazon S3. The requirement is long-term retention of seven years with concurrent access by a reporting tool. Amazon S3 provides highly durable, scalable object storage at low cost. Designed for long-term data retention, it supports concurrent access for multiple clients and integrates with analytics tools. Life cycle policies can transition data to lower cost storage classes for archival while maintaining accessibility. This delivers the most cost-effective and scalable solution. White options are incorrect. A Amazon EBS EBS is block storage attached to a single EC2 instanc ✅

---

**11. A media company collects and analyzes user activity data on premises. The company wants to migrate this capability to AWS. The user activity data store will continue to grow and will be pabytes in size. The company needs to build a highly available data ingestion solution that facilitates ondemand analytics of existing data and new data with SQL. Which solution will meet these requirements with the least operational overhead? A. Send activity data to an Amazon Kinesis data stream. Configure the stream to deliver the data to an Amazon S3 bucket. B. Send activity data to an Amazon Kinesis data firehost delivery stream. Configure the stream to deliver the data to an Amazon Redshift cluster. C. Place activity data in an Amazon S3 bucket. Configure Amazon S3 to run an AWS Lambda function on the data as the data arrives in the S3 bucket. D. Create an injection service on Amazon EC2 instances that are spread across multiple availability zones. Configure the service to forward data to an Amazon RDS multi-AZ database.**
- A. Send activity data to an Amazon Kinesis data stream. Configure the stream to deliver the data to an Amazon S3 bucket. The requirement is panabyte scale storage with highly available ingestion and ondemand SQL analytics for both historical and new dat ✅
- B. Send activity data to an Amazon Kinesis data fire host delivery stream. Configure the stream to deliver the data to an Amazon Redshift cluster. Amazon Redshift requires cluster management and scaling for pabyte scale workloads. It introduces higher operational overhead compared to querying data directly in S3. It is less cost-effective for long-term massive scale storage.
- C. Place activity data in an Amazon S3 bucket. Configure Amazon S3 to run an AWS
- D. Option D

---

**12. A company needs to retain its AWS cloud trail logs for 3 years. The company is enforcing cloud trail across a set of AWS accounts by using AWS organizations from the parent account. The cloud trail target S3 bucket is configured with S3 versioning enabled. An S3 life cycle policy is in place to delete current objects after 3 years. After the fourth year of use of the S3 bucket, the S3 bucket metrics show that the number of objects has continued to rise. However, the number of new cloud trail logs that are delivered to the S3 bucket has remained consistent. Which solution would delete objects that are older than 3 years in the most cost-effective manner? A. Configure the organization centralized cloud trail to expire objects after three years. B. Configure the S3 life cycle policy to delete previous versions as well as current versions. C. Create an AWS Lambda function to enumerate and delete objects from Amazon S3 that are older than 3 years. D. Configure the parent account as the owner of all objects that are delivered to the S3 bucket.**
- A. Configure the organization centralized cloud trail to expire objects after 3 years. Cloud trail does not manage S3 object life cycle. Retention and deletion must be handled by S3 life cycle policies.
- B. Configure the S3 life cycle policy to delete previous versions as well as current versions. S3 versioning is enable ✅
- C. Create an AWS
- D. Configure the parent account as the owner of all objects that are delivered to the S3 bucket. Object ownership does not affect life cycle expiration behavior and does not resolve the accumulation of non-current object versions.

---

**13. A company manages its own Amazon EC2 instances that run my SQL databases. The company is manually managing replication and scaling as demand increases or decreases. The company needs a new solution that simplifies the process of adding or removing compute capacity to or from its database tier as needed. The solution also must offer improved performance, scaling, and durability with minimal effort from operations. Which solution meets these requirements? A. Migrate the database to Amazon Aurora Serverless for Aurora MySQL. B. Migrate the databases to Amazon Aurora Serverless for Aurora PostgreSQL. C. Combine the databases into one larger MySQL database. Run the larger database on larger EC2 instances. D. Create an EC2 autoscaling group for the database tier. Migrate the existing databases to the new environment.**
- A. Migrate the databases to Amazon Aurora Serverless for Aurora MySQL. The requirement is simplified scaling, improved performance and durability, and minimal operational effort. Amazon Aurora Serverless for Aurora MySQL automatically scales compute capacity based on workload demand and removes the need to manually manage replication or instance sizing. Aurora provides higher performance and durability compared to self-managed MySQL on EC2 with automated backups, replication and high availability builtin. This directly addresses scaling and operational burden. Why the options are incorrect ✅
- B. Migrate the databases to Amazon Aurora serverless for Aurora PostgreSQL. The existing databases are MySQL. Migrating to PostgreSQL introduces unnecessary engine changes, increasing migration complexity and potential application modifications. The requirement is simplification, not database engine replacement.
- C. Combine the databases into one larger MySQL database. run the larger database on larger EC2 instances. This does not solve operational complexity, the company would still manually manage scaling, replication, backups, and durability. Vertical scaling also has limits and downtime implications.
- D. Create an EC2 autoscaling group for the database tier. Migrate the existing databases to the new environment. Databases are stateful workloads and cannot scale horizontally using a standard EC2 autoscaling group without complex replication management. This increases operational complexity rather than reducing it.

---

**14. A company is concerned that two net instances in use will no longer be able to support the traffic needed for the company's application. A solutions architect wants to implement a solution that is highly available, fault tolerant, and automatically scalable. What should the solutions architect recommend? A, remove the two net instances and replace them with two net gateways in the same availability zone. B, use autoscaling groups with network load balancers for the net instances in different availability zones. C. Remove the two net instances and replace them with two net gateways in different availability zones. D. Replace the two net instances with spot instances in different availability zones and deploy a network load balancer.**
- A. Option A
- B. Use autoscaling groups with network load balancers for the net instances in different availability zones. Managing net instances with autoscaling and load balancers increases operational complexity. Net gateways already provide managed scalability without requiring custom scaling or load balancing logic.
- C. Remove the two net instances and replace them with two net gateways in different availability zones. Net gateways are managed services that provide automatic scaling, high availability within an availability zone, and fault tolerance without requiring instance management. Deploying one net gateway per availability zone ensures resilience across a failures. This eliminates the operational burden of maintaining net instances while delivering automatic scalability and reliability. Why data options are incorrect? A remove the two net instances and replace them with two net gateways in the same availability zon ✅
- D. Replace the two net instances with spot instances in different availability zones and deploy a network load balancer. Spot instances can be interrupted at any time making them unsuitable for critical networking components. This approach reduces reliability and increases operational risk.

---

**15. An application runs on an Amazon EC2 instance that has an elastic IP address in VPCA. The application requires access to a database in VPCB. Both VPCs are in the same AWS account. Which solution will provide the required access most securely? A create a DB instance security group that allows all traffic from the public IP address of the application server in VPCA. B. Configure a VPC peering connection between VPCA and VPCB. C. Make the DB instance publicly accessible. Assign a public IP address to the DB instance. D. Launch an EC2 instance with an elastic IP address into VPCB. Proxy all requests through the new EC2 instance.**
- A. Option A
- B. Configure a VPC peering connection between VPCA and VPC ✅
- C. Make the DB instance publicly accessible. Assign a public IP address to the DB instance. Exposing the database publicly significantly increases the attack surface and is not considered secure architecture for internal application communication.
- D. Launch an EC2 instance with an elastic IP address into VPCB. Proxy all requests through the new EC2 instance. This adds unnecessary infrastructure, increases operational overhead, and still involves public IP exposure. It does not provide a more secure solution than private VPC peering.

---

**16. An application running on an Amazon EC2 instance in VPCA needs to access files in another EC2 instance in VPCB. Both VPCs are in separate AWS accounts. The network administrator needs to design a solution to configure secure access to the EC2 instance in VPCB from VPCA. The connectivity should not have a single point of failure or bandwidth concerns. Which solution will meet these requirements? A. Set up a VPC pairing connection between VPCA and VPCB. B. Set up VPC gateway endpoints for the EC2 instance running in VPCB. C. Attach a virtual private gateway to VPCB and set up routing from VPCA. D. Create a private virtual interface for the EC2 instance running in VPCB and add appropriate routes from VPCA.**
- A. Set up a VPC peering connection between VPCA and VPC ✅
- B. Set up VPC gateway endpoints for the EC2 instance running in VPCB. Gateway endpoints are used for private connectivity to AWS services such as S3 and DynamoDB. They do not provide connectivity between VPCs or to EC2 instances.
- C. Attach a virtual private gateway to VPCB and set up routing from VPCA. A virtual private gateway is used for VPN or direct connect connections between on- premises networks and AWS. It is not designed for VPC toVPC communication within AWS accounts.
- D. Create a VIF for the EC2 instance running in VPCB and add appropriate routes from VPCA. A private VIF is part of AWS direct connect and is used to connect on premises environments to AWS. It is not applicable for connectivity between two VPCs in AWS.

---

**17. A solutions architect needs to design a new micros service for a company's application. Clients must be able to call a HTTPS endpoint to reach the micros service. The micros service also must use AWS identity and access management to authenticate calls. The solutions architect will write the logic for this micros service by using a single AWS lambda function that is written in go 1.x. Which solution will deploy the function in the most operationally efficient way. A create an Amazon API gateway rest API. Configure the method to use the lambda function. Enable AM authentication on the API. B create a Lambda function URL for the function. Specify AWS AM as the authentication type. C. Create an Amazon CloudFront distribution. Deploy the function to Lambda at edge. Integrate AM authentication logic into the Lambda at edge function. D. Create an Amazon CloudFront distribution. Deploy the function to CloudFront functions. Specify AWS AM as the authentication type.**
- A. Option A
- B. Create a lambda function URL for the function. Specify AWS AM as the authentication typ ✅
- C. Create an Amazon CloudFront distribution. Deploy the function to
- D. Create an Amazon CloudFront distribution. Deploy the function to CloudFront functions. Specify AWS AM as the authentication type. CloudFront functions are designed for lightweight request and response manipulation and do not support full application logic execution or AM authentication in this manner.

---

**18. A company previously migrated its data warehouse solution to AWS. The company also has an AWS direct connect connection. Corporate office users query the data warehouse using a visualization tool. The average size of a query returned by the data warehouse is 50 MB and each web page sent by the visualization tool is approximately 500 KB. Result sets returned by the data warehouse are not cached. Which solution provides the lowest data transfer egress cost for the company? A host the visualization tool on premises and query the data warehouse directly over the internet. B host the visualization tool in the same AWS region as the data warehouse. Access it over the internet. C. Host the visualization tool on premises and query the data warehouse directly over a direct connect connection at a location in the same AWS region. D. host a visualization tool in the same AWS region as the data warehouse and access it over a direct connect connection at a location in the same region.**
- A. host the visualization tool on premises and query the data warehouse directly over the internet. Each 50 MB query result would traverse the internet from AWS to on premises incurring significant data egress charges.
- B. Host the visualization tool in the same AWS region as the data warehous ✅
- C. Host the visualization tool on premises and query the data warehouse directly over a direct connect connection at a location in the same AWS region. Although direct connect can reduce transfer costs compared to the internet, data transferred from AWS to on premises still incurs direct connect data transfer out charges. The large 50 MB result sets would generate ongoing egress costs. The host the visualization tool in the same AWS region as the data warehouse and access it over a direct connect connection at a location in the same region.
- D. Option D

---

**19. An online learning company is migrating to the AWS cloud. The company maintains its student records in a postgrql database. The company needs a solution in which it data is available and online across multiple AWS regions at all times. Which solution will meet these requirements with the least amount of operational overhead? A migrate the PostgresQL database to a PostgresQL cluster on Amazon EC2 instances. B migrate the PostgresQL database to an Amazon RDS for PostgresQLDB instance with the multi-AZ feature turned on. C. Migrate the PostgresQL database to an Amazon RDS for PostgresQLDB instance. Create a read replica in another region. D. Migrate the Postgregql database to an Amazon RDS for Postgrresqld DB instance. Set up DB snapshots to be copied to another region.**
- A. Migrate the Postgregql database to a PostgreSQSQL cluster on Amazon EC2 instances. Running PostgresQL on EC2 requires manual management of replication, backups, patching, and failover. This increases operational overhead significantly.
- B. Migrate the PostgresQL database to an Amazon RDS for PostgresQLDB instance with the multi-AZ feature turned on. Multi-AZ provides high availability within a single region only. It does not provide cross region availability.
- C. Migrate the PostgresQL database to an Amazon RDS for PostgresQLDB instanc ✅
- D. Migrate the PostgresQL database to an Amazon RDS for PostgresQLDB instance. Set up DB snapshots to be copied to another region. Snapshots are point backups and are not continuously online. Restoring from a snapshot would require manual intervention and downtime.

---

**20. A company has a three- tier web application that is deployed on AWS. The web servers are deployed in a public subnet in a VPC. The application servers and database servers are deployed in private subnets in the same VPC. The company has deployed a thirdparty virtual firewall appliance from AWS marketplace in an inspection VPC. The appliance is configured with an IP interface that can accept IP packets. A solution's architect needs to integrate the web application with the appliance to inspect all traffic to the application before the traffic reaches the web server. Which solution will meet these requirements with the least operational overhead?**
- A. Option A
- B. Option B
- C. Option C
- D. Deploy a gateway load balancer in the inspection VP ✅

---

**21. A solutions architect is using Amazon S3 to design the storage architecture of a new digital media application. The media files must be resilient to the loss of an availability zone. Some files are accessed frequently while other files are rarely accessed in an unpredictable pattern. The solutions architect must minimize the costs of storing and retrieving the media files. Which storage option meets these requirements?**
- A. Option A
- B. S3 intelligent tiering. S3 intelligent tiering is designed for data with unpredictable access patterns. It automatically moves objects between frequent and infrequent access tiers based on usage without performance impact or retrieval chargers. ✅
- C. S3 standard IIA.
- D. S31 zone IIA. This stores data in a single A only which does not meet the resiliency requirement against a loss.

---

**22. A company is storing backup files by using Amazon S3 standard storage. The files are accessed frequently for 1 month. However, the files are not accessed after 1 month. The company must keep the files indefinitely. Which storage solution will meet these requirements most cost- effectively?**
- A. Option A
- B. Create an S3 life cycle configuration to transition objects from S3 standard to S3 Glacier deep archive after 1 month. Since the files are frequently accessed for the first month but then rarely or never accessed afterwards, the most cost-effective option is to automatically transition them into S3 Glacier deep archiv ✅
- C. S3 standard IIA.
- D. S3 one zone IIA.

---

**23. A company observes an increase in Amazon EC2 costs in its most recent bill. The billing team notices unwanted vertical scaling of instance types for a couple of EC2 instances. A solutions architect needs to create a graph comparing the last two months of EC2 costs and perform an in-depth analysis to identify the root cause of the vertical scaling. How should the solutions architect generate the information with the least operational overhead?**
- A. AWS budgets. Budgets are used for setting thresholds and alerts not for performing in-depth cost analysis or graphing historical usage by instance type.
- B. Use cost explorer's granular filtering feature to perform an in-depth analysis of EC2 costs based on instance types. AWS Cost explorer is the most straightforward tool for analyzing costs with minimal operational overhea ✅
- C. Billing and cost management dashboard graphs. This provides only highle costs by service. It doesn't allow the detailed breakdown by instance type needed to identify vertical scaling. D AWS cost and usage reports with quicksite. This provides the most detailed reporting but requires significant setup. It has higher operational overhead compared to cost explorer.
- D. Option D

---

**24. A company needs to review its AWS cloud deployment to ensure that its Amazon S3 buckets do not have unauthorized configuration changes. What should a solutions architect do to accomplish this goal?**
- A. Turn on AWS config with the appropriate rules. AWS config continuously monitors and records AWS resource configurations including Amazon S3 bucket policies and settings. By enabling config with manage rules, you can detect unauthorized or non-compliant configuration changes in real tim ✅
- B. AWS trusted advisor. This provides best practice checks but is not continuous monitoring of configuration changes. Is more of a periodic advisory tool. See, Amazon Inspector Inspector is focused on assessing EC2 instances and container workloads for vulnerabilities, not on monitoring S3 configuration changes.
- C. Option C
- D. Amazon S3 server access logging with event bridge. Server access logs track requests to objects, not configuration changes to the bucket itself. This wouldn't reliably detect unauthorized changes to S3 settings.

---

**25. A company is migrating applications to AWS. The applications are deployed in different accounts. The company manages the accounts centrally by using AWS organizations. The company's security team needs an SSO solution across all the company's accounts. The company must continue managing the users and groups in his on- premises self-managed Microsoft Active Directory. Which solution will meet these requirements?**
- A. Enable AWS SSO from the AWS SSO consol ✅
- B. Two-way trust.
- C. Use AWS directory service only. By itself, directory service with a two-way trust doesn't provide SSO integration across AWS accounts. You still need AWS SSO AM identity center.
- D. Deploy an IDP on premises. While possible, it requires building and maintaining your own IDP which adds operational overhead. AWS SSO with directory service already provides a managed solution.

---

**26. A development team runs monthly resource intensive tests on its general purpose Amazon RDS for MySQL DB instance with performance insights enabled. The testing lasts for 48 hours once a month and is the only process that uses the database. The team wants to reduce the cost of running the tests without reducing the compute and memory attributes of the DB instance. Which solution meets these requirements most cost- effectively?**
- A. Option A
- B. Autoscaling with the DB instance. RDS does not support autoscaling of compute like EC2. Only Aurora offers some scaling options not applicable here.
- C. Create a snapshot when tests are complete ✅
- D. Modify the DB instance to a low capacity instance. This reduces costs, but it also reduces compute and memory capacity, which the team explicitly wants to avoid.

---

**27. A company that hosts its web application on AWS wants to ensure all Amazon EC2 instances, Amazon RDSDB instances, and Amazon Redshift clusters are configured with tax. The company wants to minimize the effort of configuring and operating this check. What should a solutions architect do to accomplish this?**
- A. Use AWS config rules to define and detect resources that are not properly tagge ✅
- B. Cost explorer. Cost explorer reports on tag usage or cost allocation but does not enforce or detect missing tags on resources.
- C. 
- D. Option D

---

**28. A development team needs to host a website that would be accessed by other teams. The website contents consist of HTML, CSS, client site JavaScript, and images. Which method is the most cost-effective for hosting the website?**
- A. AWS Fargate.
- B. Create an Amazon S3 bucket and host the website ther ✅
- C. Amazon EC2. You would need to provision, configure, patch, and manage a server 24/7, which is far more expensive and operationally heavy than S3. D application load balancer plus
- D. Option D

---

**29. A company hosts its multi-ter applications on AWS. For compliance, governance, auditing, and security, the company must track configuration changes on its AWS resources and record a history of API calls made to these resources. What should a solutions architect do to meet these requirements?**
- A. Option A
- B. Use AWS Config to track configuration changes and AWS Cloud Trail to record API calls. AWS Config continuously records and evaluates the configuration of AWS resources, providing a history of configuration changes for compliance and auditing. AWS Cloud Trail records all API calls made to AWS resources, giving a complete audit trail of who did what and when. Together, they meet the compliance, governance, auditing, and security requirements. ✅
- C. Config plus cloudatch. CloudWatch is for monitoring metrics and logs not for recording API calls.
- D. Cloud trail plus cloudatch. Cloud trail can track API calls but does not provide detailed resource configuration history which is required.

---

**30. A company needs the ability to analyze the log files of his proprietary application. The logs are stored in JSON format in an Amazon S3 bucket. Queries will be simple and will run on demand. A solutions architect needs to perform the analysis with minimal changes to the existing architecture. What should the solutions architect do to meet these requirements with the least amount of operational overhead?**
- A. Amazon Redshift.
- B. Amazon CloudWatch logs.
- C. Use Amazon Athena directly with Amazon S3 to run the queries as neede ✅
- D. AWS Glue plus EMR Spark.

---

**31. An application runs on an Amazon EC2 instance in a VPC. The application processes logs that are stored in an Amazon S3 bucket. The EC2 instance needs to access the S3 bucket without connectivity to the internet. Which solution will provide private network connectivity to Amazon S3?**
- A. Create a gateway VPC endpoint to the S3 bucket. A gateway VPC endpoint allows private connectivity between your VPC and Amazon S3 without needing an internet gateway net device or VPN connection. This enables the EC2 instance to access the S3 bucket directly over the AWS network which is exactly what is needed her ✅
- B. Stream the logs to Amazon CloudWatch logs.
- C. Create an instance profile on Amazon EC2. An instance profile only grants AM permissions. It does not provide network connectivity. Without internet access or a VPC endpoint, the instance cannot reach S3.
- D. Create an Amazon API gateway API with a private link. API gateway is not used to provide direct connectivity to S3. it would add a necessary complexity and still wouldn't solve the basic private connectivity requirement.

---

**32. A company is hosting a web application on AWS using a single Amazon EC2 instance that stores user uploaded documents in an Amazon EBS volume. For better scalability and availability, the company duplicated the architecture and created a second EC2 instance and EBS volume in another availability zone, placing both behind an application load balancer. After completing this change, users reported that each time they refreshed the website, they could see one subset of their documents or the other, but never all of the documents at the same time. What should a solutions architect propose to ensure users see all of the documents at once?**
- A. Option A
- B. Configure the application load balancer to direct a user to the server with the documents. This creates sticky sessions but doesn't scale properly and fails if that instance goes down. Users would still not see all documents at once.
- C. Copy the data from both EBS volumes to Amazon EFS. Modify the application to save new documents to Amazon EFS. Amazon EBS volumes are tied to a single instance and a when you scale to multiple instances across as each EBS volume only contains its own subset of files. The correct solution for shared storage across multiple instances and AS is Amazon EFS which provides a scalable fully managed network file system accessible by all EC2 instances in the VPC at the same tim ✅
- D. Configure the application load balancer to send the request to both servers. An ALB does not replicate requests to multiple targets. Even if it did, the problem is storage synchronization, not request routing.

---

**33. A company has an application that ingests incoming messages. Dozens of other applications and microservices then quickly consume these messages. The number of messages varies drastically and sometimes increases suddenly to 100,000 each second. The company wants to decouple the solution and increase scalability. Which solution meets these requirements?**
- A. Option A
- B. Option B
- C. Option C
- D. Publish the messages to an Amazon simple notification service topic with multiple Amazon simple Q service subscriptions. Configure the consumer applications to process the messages from the cues. This solution decouples producers and consumers, scales automatically, and allows many consumers to independently process the same message stream. SNS fans out messages to multiple SQSQs and each application or micros service can consume from its own queue at its own pac ✅

---

**34. A company is running an SMB file server in its data center. The file server stores large files that are accessed frequently for the first few days after the files are created. After 7 days, the files are rarely accessed. The total data size is increasing and is close to the company's total storage capacity. A solutions architect must increase the company's available storage space without losing low latency access to the most recently accessed files. The solutions architect must also provide file life cycle management to avoid future storage issues. Which solution will meet these requirements?**
- A. Use AWS data sync. Data sync copies files but does not extend on premises storage seamlessly. Users will still run into capacity issues locally and it doesn't provide automatic life cycle management.
- B. Create an Amazon S3 file gateway to extend the company's storage spac ✅
- C. Amazon FSX for Windows file server. FSX provides a managed SMB file system but does not automatically handle file life cycle management or offload to cheaper storage tiers.
- D. Install a utility on each user's computer to access Amazon S3.

---

**35. A company has an application that runs on Amazon EC2 instances and uses an Amazon Aurora database. The EC2 instances connect to the database by using usernames and passwords that are stored locally in a file. The company wants to minimize the operational overhead of credential management. What should a solutions architect do to accomplish this goal?**
- A. Option A ✅
- B. AWS Systems Manager Parameter Store. Parameter store can securely store credentials, but automatic rotation is not natively supported for Aurora credentials. It would require additional setup with
- C. Option C
- D. Option D

---

**36. A company performs monthly maintenance on its AWS infrastructure. During these maintenance activities, the company needs to rotate the credentials for its Amazon RDS from MySQL databases across multiple AWS regions. Which solution will meet these requirements with the least operational overhead?**
- A. Store the credentials as secrets in AWS secrets manager. Use multi-reion secret replication for the required regions. Configure secrets manager to rotate the secrets on a schedul ✅
- B. Systems manager parameter store. Parameter store can store secrets but it does not support multi-reion secret replication natively and rotation requires extra custom automation. Has more overhead than secrets manager. See Amazon S3 with event bridge and lambda. Storing credentials in S3 is insecure and requires building custom rotation logic with lambda and event bridge. Much more operational burden.
- C. Option C
- D. KMS plus DynamoDB global table plus lambda.

---

**37. A company runs an e-commerce application on Amazon EC2 instances behind an application load balancer. The instances run in an Amazon EC2 autoscaling group across multiple availability zones. The autoscaling group scales based on CPU utilization metrics. The e-commerce application stores the transaction data in a MySQL 8.0 database that is hosted on a large EC2 instance. The database's performance degrades quickly as application load increases. The application handles more read requests than write transactions. The company wants a solution that will automatically scale the database to meet the demand of unpredictable read workloads while maintaining high availability. Which solution will meet these requirements?**
- A. Amazon Redshift. Red Shift is a data warehouse optimized for analytics not for OLTP like e-commerce. Not suitable for this use case.
- B. Amazon RDS single a with readers. A single a deployment lacks high availability. If the a fails, the database becomes unavailable. Also, RDS does not provide automatic scaling of read replicas like Aurora does.
- C. Use Amazon Aurora with a multi-AZ deployment. Configure Aurora Autoscaling with Aurora replicas. Aurora is fully managed, highly available, and compatible with MySQL 8.0. It supports Aurora replicas that can automatically scale based on read workloa ✅
- D. Amazon elastic cache for me cacheed. While caching can reduce read pressure, it does not solve database scaling or high availability for transactional data. It's a complimentary solution, not a replacement for scaling the database.

---

**38. A company recently migrated to AWS and wants to implement a solution to protect the traffic that flows in and out of the production VPC. The company had an inspection server in its on premises data center. The inspection server performed specific operations such as traffic flow inspection and traffic filtering. The company wants to have the same functionalities in the AWS cloud. Which solution will meet these requirements?**
- A. Option A
- B. Traffic mirroring. Traffic mirroring captures and copies network traffic to monitoring tools, but it does not perform filtering or enforcement. It's useful for analysis but not for real-time protection.
- C. Use AWS network firewall to create the required rules for traffic inspection and traffic filtering for the production VP ✅
- D. AWS firewall manager. Firewall manager is a centralized management tool for deploying firewall policies across accounts and VPCs. It does not itself perform traffic inspection or filtering. Is more for governance and policy enforcement using other services like network firewall or WAF.

---

**39. A company is implementing a new business application. The application runs on two Amazon EC2 instances and uses an Amazon S3 bucket for document storage. A solutions architect needs to ensure that the EC2 instances can access the S3 bucket. What should the solutions architect do to meet this requirement?**
- A. Option A ✅
- B. AM policy attached to EC2 instances. You cannot directly attach an AM policy to an EC2 instance. Policies must be attached to AM roles, groups, or users.
- C. AM group. AM groups are only for organizing AM users. They cannot be attached to EC2 instances.
- D. AM user. Attaching long-term credentials from an AM user to EC2 instances is not secure and requires manual credential management. This goes against best practices.

---

**40. A company runs multiple Windows workloads on AWS. The company's employees use Windows file shares that are hosted on two Amazon EC2 instances. The file shares synchronize data between themselves and maintain duplicate copies. The company wants a highly available and durable storage solution that preserves how users currently access the files. What should a solutions architect do to meet these requirements?**
- A. Option A
- B. Option B
- C. Extend the file share environment to Amazon FSX for Windows File Server with a multi-AZ configuration. Migrate all the data to FSX for Windows File Server. Amazon FSX for Windows file server provides a fully managed, highly available, durable file system built on Windows Server. It supports SMB protocol and Windows NTFS features such as file permissions and active directory integration with a multi-AZ deployment. FSX automatically replicates data for high availability and durability. This solution preserves the existing Windows file share access model for users while removing the need to manage EC2 based file servers. ✅
- D. Amazon EFS. EFS provides NFS access for Linux workloads, not SMB for Windows. It is not compatible with Windows fileshare requirements.

---

**41. A company is running a popular social media website. The website gives users the ability to upload images to share with other users. The company wants to make sure that the images do not contain inappropriate content. The company needs a solution that minimizes development effort. What should a solutions architect do to meet these requirements?**
- A. Amazon comprehend. Comprehend is for NLP tasks like sentiment analysis and entity extraction. It does not analyze images.
- B. Use Amazon recognition to detect inappropriate content. Use human review for low confidence predictions. Amazon recognition has built-in moderation APIs that can automatically detect inappropriate or unsafe content in images. It requires minimal development effort since it's an outofthe-box servic ✅
- C. Amazon Sage Maker.
- D. Option D

---

**42. A company wants to run its critical applications in containers to meet requirements for scalability and availability. The company prefers to focus on maintenance of the critical applications. The company does not want to be responsible for provisioning and managing the underlying infrastructure that runs the containerized workload. What should a solutions architect do to meet these requirements?**
- A. Option A
- B. Option B
- C. Use Amazon Elastic Container Service on AWS Fargat ✅
- D. ECS optimized AMI on EC2. This has the same issue as above. The company must still manage EC2 infrastructure.

---

**43. A company hosts more than 300 global websites and applications. The company requires a platform to analyze more than 30 TB of clickstream data each day. What should a solutions architect do to transmit and process the clickstream data?**
- A. Option A
- B. Option B
- C. Option C
- D. Collect the data from Amazon Kinesis data streams. Use Amazon Kinesis data fire holes to transmit the data to an Amazon S3 data lak ✅

---

**44. A company has a website hosted on AWS. The website is behind an application load balancer that is configured to handle HTTP and HTTPS separately. The company wants to forward all requests to the website so that the requests will use HTTPS. What should a solutions architect do to meet this requirement?**
- A. Update the ALB's network ACL to accept only HTTPS traffic. This would block HTTP traffic completely instead of redirecting it. Users who type HTTP would get errors instead of being redirected.
- B. Create a rule that replaces HTTP in the URL with HTTPS. ALB does not perform URL text substitution. The correct way is to use a redirect action, not string replacement.
- C. Create a listener rule on the ALB to redirect HTTP traffic to HTTPS. An application load balancer supports listener rules that can automatically redirect all HTTP requests to HTTPS. This ensures all traffic is encrypted while preserving ease of access for users who may type HTTP. ✅
- D. replace the ALB with a network load balancer. A network load balancer operates at layer 4 and does not support HTTP to HTTPS redirects. SNI support is irrelevant here.

---

**45. A hospital recently deployed a restful API with Amazon API gateway and AWS Lambda. The hospital uses API gateway and Lambda to upload reports that are in PDF format and JPEG format. The hospital needs to modify the lambda code to identify protected health information in the reports. Which solution will meet these requirements with the least operational overhead?**
- A. Option A
- B. Option B
- C. Use Amazon Textract to extract the text from the reports. Use Amazon Comprehend Medical to identify the PHI from the extracted text. Amazon Textre is purpose-built for extracting text and structured data from PDF and image files. Amazon comprehend medical is a managed NLP service specifically designed to detect and classify medical terms including PHI. This combination provides an out-of-the-box solution with minimal development and operational overhea ✅
- D. Option D

---

**46. A company hosts an application on multiple Amazon EC2 instances. The application processes messages from an Amazon SQSQ, writes to an Amazon RDS table, and deletes the message from the queue. Occasional duplicate records are found in the RDS table. The SQSQ does not contain any duplicate messages. What should a solutions architect do to ensure messages are being processed once only?**
- A. Create Q API call. Creating a new queue won't fix duplicate processing. The problem lies in timing, not in the queue itself.
- B. Add permission API call. Permissions control access to the queue but do not affect message visibility or duplicate processing.
- C. Receive message API call with wait time. This controls long polling behavior, not visibility timeout. It doesn't prevent duplicate processing.
- D. Use the change message visibility API call to increase the visibility timeout. The issue arises because if a message is not fully processed and deleted before the visibility timeout expires, it becomes visible again in the SQSQ. Another EC2 instance may then process the same message, causing duplicate records in RDS. By increasing the visibility timeout with change message visibility, you give the application enough time to finish processing and delete the message before it reappears in the queu ✅

---

**47. A company's HTTP application is behind a NLB. The NLB's target group is configured to use an Amazon EC2 autoscaling group with multiple EC2 instances that run the web service. The company notices that the NLB is not detecting HTTP errors from the application. These errors require a manual restart of the EC2 instances that run the web service. The company needs to improve the application's availability without writing custom scripts or code. What should a solutions architect do to meet these requirements?**
- A. Enable HTTP health checks on the NLB. NLBs do not support HTTP HTTPS health checks, only TCP or TLS.
- B. Chron job to restart application.
- C. Replace the NLB with an application load balancer. Enable HTTP health checks by supplying the URL of the company's application. Configure an autoscaling action to replace unhealthy instances. A NLB only supports TCP level health checks. So it cannot detect HTTP errors at the application layer. An ALB supports HTTP HTTPS health checks, allowing it to probe a specific URL and mark instances as unhealthy if they fail. When combined with autoscaling, unhealthy instances are automatically replaced, improving availability without custom scripts. ✅
- D. CloudWatch alarm on unhealthy host count. This only detects unhealthy hosts at the NLB level. It cannot identify HTTP errors in the application itself. Also, it adds unnecessary complexity compared to simply using an ALB with HTTP health checks.

---

**48. A company runs a shopping application that uses Amazon DynamoDB to store customer information. In case of data corruption, a solutions architect needs to design a solution that meets a RPO of 15 minutes and a RTO of 1 hour. What should the solutions architect recommend to meet these requirements?**
- A. Option A
- B. Configure DynamoDB point in time recovery for RPO recovery. Restore to the desired point in tim ✅
- C. Option C
- D. EBS snapshots of DynamoDB. DynamoDB does not run on EBS, so you cannot take EBS snapshots of a DynamoDB table.

---

**49. A company runs a photo processing application that needs to frequently upload and download pictures from Amazon S3 buckets that are located in the same AWS region. A solutions architect has noticed an increased cost and data transfer fees and needs to implement a solution to reduce this costs. How can the solutions architect meet this requirement?**
- A. API gateway.
- B. Option B
- C. Internet gateway. Traffic to S3 via the internet gateway still incurs regional data transfer charges. It's not cost-effective.
- D. deploy an S3VPC gateway endpoint into the VPC and attach a endpoint policy that allows access to the S3 buckets. A VPC gateway endpoint for Amazon S3 allows EC2 instances in the VPC to privately connect to S3 buckets without routing traffic through the internet or a net gateway. This eliminates data transfer fees for traffic between the VPC and S3 within the same region. It's also the most cost-effective and secure solution. ✅

---

**50. A company receives 10TB of instrumentation data each day from several machines located at a single factory. The data consists of JSON files stored on a storage area network in an on premises data center located within the factory. The company wants to send this data to Amazon S3 where it can be accessed by several additional systems that provide critical nearrealtime analytics. A secure transfer is important because the data is considered sensitive. Which solution offers the most reliable data transfer?**
- A. Data sync over public internet. This still works securely, but it is less reliable due to internet bandwidth fluctuations and potential performance bottlenecks.
- B. AWS data sync over AWS Direct Connect. AWS data sync is purpose-built for securely and efficiently transferring large amounts of data from on- premises storage to AWS services such as Amazon S3. It automates and accelerates the transfer process with built-in encryption and integrity checks. ✅
- C. DMS over public internet. AWS DMS is for migrating and replicating databases. Not for general purpose file transfers like JSON files. It's not suitable.
- D. DMS over direct connect. Again, DMS is for structured database migration or replication, not file-based data. It's the wrong service.

---

**51. A company needs to keep user transaction data in an Amazon DynamoDB table. The company must retain the data for 7 years. What is the most operationally efficient solution that meets these requirements?**
- A. Option A
- B. Use AWS backup to create backup schedules and retention policies for the tabl ✅
- C. Manual ondemand backups. Creating and managing backups manually adds significant operational overhead and doesn't scale well for seven-year retention.
- D. Event bridge plus

---

**52. A company is planning to use an Amazon DynamoDB table for data storage. The company is concerned about cost optimization. The table will not be used on most mornings. In the evenings, the read and write traffic will often be unpredictable. When traffic spikes occur, they will happen very quickly. What should a solutions architect recommend?**
- A. Create a DynamoDB table in ondemand capacity mod ✅
- B. Global secondary index. A gsi improves query flexibility but does not address cost optimization or unpredictable traffic patterns.
- C. Provision capacity with autoscaling. Autoscaling adjusts provision throughput but does not react instantly. Sudden sharp traffic spikes can exceed the provision limits and cost darling. D provision capacity with global table. Global tables are for multi-reion replication not for handling cost optimization or unpredictable traffic. This adds unnecessary complexity and cost.
- D. Option D

---

**53. A company's dynamic website is hosted using on premises servers in the United States. The company is launching its product in Europe and it wants to optimize site loading times for new European users. The site's backend must remain in the United States. The product is being launched in a few days and an immediate solution is needed. What should the solutions architect recommend?**
- A. Option A
- B. Option B
- C. Use Amazon CloudFront with a custom origin pointing to the on premises servers. Amazon CloudFront is a CDN that caches content at AWS edge locations worldwide, including Europ ✅
- D. Route 53 geoproximity routing. This only directs users to specific endpoints. It doesn't cache or optimize performance for European users.

---

**54. A company has a production web application in which users upload documents through a web interface or a mobile app. According to a new regulatory requirement, new documents cannot be modified or deleted after they are stored. What should a solutions architect do to meet this requirement?**
- A. store the uploaded documents in an Amazon S3 bucket with S3 versioning and S3 object lock enable ✅
- B. S3 life cycle policy. Life cycle policies move data between storage classes but they don't prevent modification or deletion.
- C. S3 virgining plus ACL read only. Virgining preserves older coffees, but without object lock, objects can still be deleted, and ACL's don't enforce worm compliance.
- D. Amazon EFS in readonly mode. EFS doesn't provide worm protection. Data could still be deleted or modified by users with right access before the readonly setting is applied.

---

**55. A company uses Amazon S3 to store its confidential audit documents. The S3 bucket uses bucket policies to restrict access to audit team am user credentials according to the principle of lease privilege. Company managers are worried about accidental deletion of documents in the S3 bucket and want a more secure solution. What should a solutions architect do to secure the audit documents?**
- A. Enable the versioning and MFA delete features on the S3 bucket. S3 versioning ensures that if an object is deleted, previous versions are preserved and can be recovere ✅
- B. Enable MFA on AM users. MFA protects AM login but does not prevent S3 object deletion. It only secures account access, not bucket operations.
- C. S3 life cycle policy to deny delete during audit dates. Life cycle policies manage storage class transitions [snorts] and expiration. They cannot enforce delete restrictions based on audit dates.
- D. KMS encryption with restricted access. Encrypting with KMS secures data at rest but does not prevent accidental deletion of objects in the S3 bucket.

---

**56. A company has applications that run on Amazon EC2 instances in a VPC. One of the applications needs to call the Amazon S3 API to store and read objects. According to the company's security regulations, no traffic from the applications is allowed to travel across the internet. Which solution will meet these requirements?**
- A. Option A ✅
- B. S3 bucket in a private subnet. S3 is a regional service not deployed inside a subnet. You cannot place an S3 bucket in a subnet.
- C. S3 bucket in the same region. Even if the bucket is in the same region, traffic will still flow over the internet unless a VPC endpoint is used.
- D. Net gateway in the same subnet. A net gateway still routes traffic through the internet. It does not meet the requirement of avoiding internet traffic.

---

**57. An application allows users at a company's headquarters to access product data. The product data is stored in an Amazon RDS MySQL DB instance. The operations team has isolated an application performance slowdown and wants to separate read traffic from write traffic. A solutions architect needs to optimize the application's performance quickly. What should the solutions architect recommend?**
- A. The secondary in a multi-AZ setup is strictly for failover, not for read traffic. C read replicas with half the resources. While cheaper, this risks performance degradation and replication lag under heavy read loads. it doesn't meet the requirement to optimize performance quickly.
- B. Option B
- C. Option C
- D. Create read replicas for the databas ✅

---

**58. A company has a large Microsoft SharePoint deployment running on premises that requires Microsoft Windows shared file storage. The company wants to migrate this workload to the AWS cloud and is considering various storage options. The storage solution must be highly available and integrated with Active Directory for access control. Which solution will satisfy these requirements?**
- A. Amazon EFS. EFS supports NFS, not SMB is not suitable for Windows-based SharePoint storage. B AWS storage gateway. This provides SMB access backed by S3, but is better for hybrid cloud backup or extending storage, not as a primary highly available backend for SharePoint.
- B. Option B
- C. Amazon S3 bucket mounted to Windows. S3 is object storage, not a file system. It cannot natively provide SMB file shares or full active directory integration.
- D. Create an Amazon FSX for Windows File Server file system on AWS and set the Active Directory domain for authentication. Amazon FSX for Windows file server provides a fully managed, highly available Windows native file system. It supports SMB protocol, integrates directly with Active Directory for access control, and is designed to replace traditional Windows file servers or shared storag ✅

---

**59. A company is implementing a shared storage solution for a gaming application that is stored in an on premises data center. The company needs the ability to use Luster clients to access data. The solution must be fully managed. Which solution meets these requirements?**
- A. Option A
- B. Option B
- C. Amazon EFS. EFS supports NFS for Linux workloads, not Luster. Is not suitable for applications requiring Luster protocol.
- D. Create an Amazon FSX for Luster file system. Attach the file system to the origin server. Connect the application server to the file system. Amazon FSX for Luster is a fully managed file system that provides high performance shared storage with native Luster protocol support. It is specifically designed for workloads such as high performance computing, machine learning, and gaming that require fast and parallel access to shared dat ✅

---

**60. A company's containerized application runs on an Amazon EC2 instance. The application needs to download security certificates before it can communicate with other business applications. The company wants a highly secure solution to encrypt and decrypt the certificates in near real time. The solution also needs to store data in highly available storage after the data is encrypted. Which solution will meet these requirements with the least operational overhead?**
- A. Option A
- B. 
- C. Create an AWS KMS customer manage key. Allow the EC2 role to use the KMS key for encryption operations. Store the encrypted data on Amazon S3. AWS KMS provides highly secure nearrealtime encryption and decryption using customer managed keys with minimal operational overhea ✅
- D. KMS plus EBS. EBS encryption is at rest only and tied to a specific volume. It does not provide flexible, durable, highly available storage across the application like S3 does.

---

**61. A company has an AWS Glue extract, transform, and load job that runs every day at the same time. The job processes XML data that is in an Amazon S3 bucket. New data is added to the S3 bucket every day. A solutions architect notices that AWS Glue is processing all the data during each run. What should the solutions architect do to prevent AWS Glue from reprocessing old data?**
- A. Edit the job to use job bookmarks. AWS Glue job bookmarks track previously processed data and ensure that ETL jobs only process new data in subsequent runs. This prevents glue from reprocessing old data making the job more efficient and cost-effectiv ✅
- B. Delete data after processing. This would prevent reprocessing but it also removes the raw data which may be needed for auditing, reprocessing or compliance. Not ideal.
- C. Set number of workers to one. This reduces parallelism and slows down the job but does nothing to prevent old data from being reprocessed.
- D. Use fine matches ML transform.

---

**62. A company is preparing to deploy a new serverless workload. A solutions architect must use the principle of lease privilege to configure permissions that will be used to run an AWS Lambda function. An Amazon event bridge rule will invoke the function. Which solution meets these requirements?**
- A. Option A
- B. Option B
- C. Option C
- D. Add a resource-based policy to the function with lambda invoke function as the action and service events Amazon AWS.com as the principl ✅

---

**63. A company is preparing to store confidential data in Amazon S3. For compliance reasons, the data must be encrypted at rest. Encryption key usage must be locked for auditing purposes. Keys must be rotated every year. Which solution meets these requirements and is the most operationally efficient?**
- A. Option A
- B. Ses3. This encrypts data at rest but does not provide key usage logs or annual key rotation.
- C. SSKMS with manual rotation. This provides compliance and logging but requires manual effort to rotate keys annually making it less operationally efficient than automatic rotation.
- D. Server site encryption with AWS KMS keys with automatic rotation. S SSKMS integrates Amazon S3 with AWS KMS which provides key usage logging in AWS cloud trail for auditing. KMS supports automatic key rotation every year which removes the need for manual management. ✅

---

**64. A bicycle sharing company is developing a multi-ter architecture to track the location of its bicycles during peak operating hours. The company wants to use these data points in its existing analytics platform. A solutions architect must determine the most viable multi-ter option to support this architecture. The data points must be accessible from the REST API. Which action meets these requirements for storing and retrieving location data?**
- A. Athena with S3. Athena is for ad hoc queries over data in S3. It is not designed for ingesting and serving real-time streaming location data. B API gateway with
- B. Option B
- C. Option C
- D. Use Amazon API gateway with Amazon Kinesis data analytics. Here's why. The requirement is to track bicycle location data in real time during peak hours and make the data available to the existing analytics platform. API gateway provides the rest API interface for ingesting data points. Kinesis data analytics can process the streaming location data in near real time and make it available for analytics. This architecture is scalable, low latency and fits the multi-ter design. ✅

---

**65. A medical records company is hosting an application on Amazon EC2 instances. The application processes customer data files that are stored on Amazon S3. The EC2 instances are hosted in public subnets. The EC2 instances access Amazon S3 over the internet, but they do not require any other network access. A new requirement mandates that the network traffic for file transfers take a private route and not be sent over the internet. Which change to the network architecture should a solutions architect recommend to meet this requirement?**
- A. Net gateway net still routes traffic through the internet which does not meet the requirement of keeping file transfer traffic private. B restricts outbound security group to S3 prefix list. This limits destinations but still sends traffic over the internet path to S3. It doesn't satisfy the requirement.
- B. Option B
- C. Move the EC2 instances to private subnets. Create a VPC endpoint for Amazon S3 and link the endpoint to the route table for the private subnets. An S3 VPC endpoint allows EC2 instances to access Amazon S3 privately without routing traffic over the internet. Moving EC2 instances to private subnets ensures they no longer require an internet gateway or public IPs. Keeping traffic secure and privat ✅
- D. Remove IGW plus use direct connect. Direct connect provides a private path but it is unnecessary for accessing S3 from EC2 in the same region. An S3V VPC endpoint is simpler, cheaper and designed for this use case.

---
