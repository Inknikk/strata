# SAA-C03 Debian Course Bank 2 (Q66-Q105)

**1. A company stores its application logs in an Amazon CloudWatch logs lock group. A new policy requires the company to store all application logs in Amazon Open Search in near real time. Which solution will meet this requirement with the least operational overhead?**
- A. Configure a CloudWatch locks subscription to stream the logs to Amazon Open Search Servic ✅
- B. 
- C. Kinesis data fire hose. Firehost can deliver logs to open search but cloudatch logs cannot directly send logs to fire host. You would need an intermediate subscription filter to lambda or kinesis data streams. It adds complexity.
- D. Kinesis agent plus data streams.

---

**2. A company is building a web-based application running on Amazon EC2 instances in multiple availability zones. The web application will provide access to a repository of text documents totaling about 900 TB in size. The company anticipates that the web application will experience periods of high demand. A solutions architect must ensure that the storage component for the text documents can scale to meet the demand of the application at all times. The company is concerned about the overall cost of the solution. Which storage solution meets these requirements most cost effectively?**
- A. Option A
- B. Option B
- C. Amazon Open Search Service.
- D. Amazon S3. Amazon S3 is the most cost-effective and scalable option for storing 900TB of text documents. It has virtually unlimited scalability, highly available and durable, cost optimized, integrates with EC2based applications using the SDKs, REST API or S3VPC endpoints and can handle high demand spikes without manoscaling. ✅

---

**3. A global company is using Amazon API gateway to design REST APIs for its loyalty club users in the US East1 region and the AP Southeast 2 region. A solutions architect must design a solution to protect these API gateway managed REST APIs across multiple accounts from SQL injection and cross-sight scripting attacks. Which solution will meet these requirements with the least amount of administrative effort?**
- A. Set up AWSW AF in both regions. Associate regional web ACL with an API stag ✅
- B. AWS firewall manager. Firewall manager centrally manages WAF rules across accounts but it is not required here unless the company needs centralized multi-account policy enforcement. It adds extra setup overhead compared to directly using AWSW AF.
- C. AWS shield in both regions. Shield protects against DOS attacks at layer 3 and layer 4, not against application level threats like SQL injection or cross-ite scripting.
- D. AWS shield in one region. This has the same issue as above. Plus, only deploying in one region wouldn't protect the APIs globally.

---

**4. A company is running an online transaction processing workload on AWS. This workload uses an unencrypted Amazon RDSDB instance in a multi-AZ deployment. Daily database snapshots are taken from this instance. What should a solutions architect do to ensure the database and snapshots are always encrypted moving forward?**
- A. Encrypt a copy of the latest DB snapshot. Replace existing DB instance by restoring the encrypted snapshot. Amazon RDS does not allow enabling encryption on an existing unencrypted DB instance directly. The correct process is to take the latest snapshot of the unencrypted DB, copy the snapshot with encryption enabled using KMS, restore a new encrypted DB instance from that encrypted snapshot and point applications to the new encrypted DB instanc ✅
- B. Create a new encrypted EBS volume and copy snapshots to it. You cannot attach EBS volume directly to RDS databases. RDS [snorts] storage is fully managed. Not applicable.
- C. Copy snapshots with encryption and restore to an existing DB instance. You cannot restore an encrypted snapshot into an existing unencrypted instance. you must restore into a new instance.
- D. Copy snapshots to S3 with S SEKMS. Even if you copy to S3, this does not create an encrypted RDS snapshot. The DB and its automated backups would remain unencrypted.

---

**5. A company wants to build a scalable key management infrastructure to support developers who need to encrypt data in their applications. What should a solutions architect do to reduce the operational burden?**
- A. Option A
- B. Use AWS key management service to protect the encryption keys. AWSKMS is a fully managed service for creating, storing, and managing encryption keys. It provides automatic key rotation, audit logging via cloud trail and integration with most AWS services, making it scalable and reducing operational overhea ✅
- C. Option C
- D. Option D

---

**6. A company has a highly dynamic batch processing job that uses many Amazon EC2 instances to complete it. The job is stateless in nature, can be started and stopped at any given time with no negative impact and typically takes upwards of 60 minutes total to complete. The company has asked the solutions architect to design a scalable and cost-effective solution that meets the requirements of the job. What should the solutions architect recommend?**
- A. Implement EC2 spot instances. Spot instances are ideal for stateless fault tolerant and flexible workloads like batch processing. They offer up to 90% cost savings compared to ondemand instances. Since the job is stateless and can be stopped and started anytime without impact, it is resilient to spot instance interruptions. This makes spot instances the most scalable and cost-effective choic ✅
- B. Reserved instances. Reserved instances are best for predictable steadystate workloads. Batch jobs with highly dynamic usage would waste reserved capacity.
- C. Ondemand instances. They provide flexibility but are more expensive than spot instances for the same workload.
- D. AWS

---

**7. A solution's architect needs to implement a solution to reduce a company's storage costs. All the company's data is in the Amazon S3 standard storage class. The company must keep all data for at least 25 years. Data from the most recent two years must be highly available and immediately retrievable. Which solution will meet these requirements?**
- A. Transition immediately to Glacierd archive. This fails the requirement because the most recent two years would not be highly available or immediately retrievable.
- B. set up an S3 life cycle policy to transition objects to S3 Glacier deep archive after 2 years. The requirement states data must be kept for 25 years. Glacier deep archive is the most cost-effective option for long-term retention. Data from the most recent two years must be highly available and immediately retrievabl ✅
- C. S3 intelligent tiering with archiving. Intelligent taring is good for unpredictable access patterns. But here the pattern is predictable. Glacier D archive is more cost effective. D one zone IIA immediately then glacier deep archive. One zone IIIA reduces cost but sacrifices availability and durability. The recent two years must be highly available. So this fails the requirement.
- D. Option D

---

**8. An application runs on Amazon EC2 instances across multiple availability zones. The instances run in an Amazon EC2 autoscaling group behind an application load balancer. The application performs best when the CPU utilization of the EC2 instances is at or near 40%. What should a solutions architect do to maintain the desired performance across all instances in the group?**
- A. Option A
- B. Use a target tracking policy to dynamically scale the autoscaling group. Target tracking scaling policies automatically adjust the number of EC2 instances in an autoscaling group to keep a specific metric near a target valu ✅
- C. Option C
- D. Scheduled scaling actions. This works only for predictable workloads. The question implies workloads very dynamically. So scheduled scaling is not suitable.

---

**9. A company is developing a file sharing application that will use an Amazon S3 bucket for storage. The company wants to serve all the files through an Amazon CloudFront distribution. The company does not want the files to be accessible through direct navigation to the S3 URL. What should a solutions architect do to meet these requirements?**
- A. Option A
- B. AM user with read permissions. CloudFront cannot assume an AM user identity directly. Not a valid way to integrate with S3.
- C. Bucket policy with CloudFront distribution ID as principle. CloudFront distribution IDs cannot be used as principles in S3 bucket policies. Only OIS are valid.
- D. Create an origin access identity. Assign the O AI to the CloudFront distribution. Configure the S3 bucket permissions so that only the OI has read permissions. An origin access identity is a special CloudFront identity that ensures CloudFront is the only service allowed to access the S3 bucket directly. By granting the O AI read access in the bucket policy, users cannot bypass CloudFront by navigating directly to the S3 URL. This setup enforces that all file access goes through CloudFront where caching, logging, and additional security can be applie ✅

---

**10. A company's website provides users with downloadable historical performance reports. The website needs a solution that will scale to meet the company's website demands globally. The solution should be cost-effective, limit the provisioning of infrastructure resources, and provide the fastest possible response time. Which combination should a solutions architect recommend to meet these requirements?**
- A. Option A ✅
- B. AWS
- C. ALB with EC2 autoscaling.
- D. Route 53 with internal ALBs. Route 53 provides DNS resolution, not content delivery. Internal ALBs are for private traffic, not global website content delivery.

---

**11. A company runs an Oracle database on premises. As part of the company's migration to AWS, the company wants to upgrade the database to the most recent available version. The company also wants to set up a disaster recovery for the database. The company needs to minimize the operational overhead for normal operations and DR setup. The company also needs to maintain access to the databases underlying operating system. Which solution will meet these requirements?**
- A. EC2 with database replication. This provides OS access but requires full management of the Oracle database. Too much operational overhead.
- B. Provider creates a virtual private gateway that is for sight to-sightVPN or direct connect not for private link connectivity between VPCs.
- C. Net gateway in company VPC. This would send traffic over the internet which breaks the requirement for private connectivity.
- D. Migrate the Oracle database to Amazon RDS custom for Oracl ✅

---

**12. A gaming company is designing a highly available architecture. The application runs on the modified Linux kernel and supports only UDP based traffic. The company needs the front-end tier to provide the best possible user experience. That tier must have low latency, route traffic to the nearest edge location, and provide static IP addresses for entry into the application endpoints. What should a solutions architect do to meet these requirements?**
- A. Route 53 plus ALB plus
- B. CloudFront plus NLB plus
- C. Configure AWS Global Accelerator to forward requests to a network load balancer. Use Amazon EC2 instances for the application in an EC2 autoscaling group. Global accelerator provides static ancast IPs, routes users to the closest AWS edge location and supports UDP traffi ✅
- D. API gateway plus ALB plus EC2. API gateway is for HTTP based APIs and does not support raw UDP traffic and ALB also doesn't support UDP.

---

**13. Hello, today we'll be going through practice questions 71 to 80 for the AWS solutions architect associate exam.  A company wants to migrate its existing on premises monolithic application to AWS. The company wants to keep as much of the front-end code and the backend code as possible. However, the company wants to break the application into smaller applications. A different team will manage each application. The company needs a highly scalable solution that minimizes operational overhead. Which solution will meet these requirements?**
- A. AWS
- B. AWS amplify plus API gateway plus lambda. Amplify is mainly for hosting front-end web and mobile apps. It doesn't address breaking the backend monolith into smaller services. See Amazon EC2 plus ALB plus autoscaling. Running on EC2 instances means continuing with a monolithic setup or manually managing services which adds more operational overhead compared to containers.
- C. Option C
- D. Host the application on Amazon Elastic Container Servic ✅

---

**14. A company recently started using Amazon Aurora as the data store for its global e-commerce application. When large reports are run, developers report that the e-commerce application is performing poorly. After reviewing metrics in Amazon CloudWatch, a solutions architect finds that the reads and CPU utilization metrics are spiking when monthly reports run. What is the most cost-effective solution?**
- A. Option A
- B. Migrate the monthly reporting to an Aurora replic ✅
- C. Larger instance class. Scaling up works but is more expensive than using replicas and it doesn't separate reporting from production workload.
- D. Increase provision IOPS. This helps if the bottleneck is storage IO, but CloudWatch also shows CPU spikes. Reporting queries are read heavy. So offloading to replicas is more effective and cheaper.

---

**15. A company runs a stateless web application in production on a group of Amazon EC2 on demand instances behind an application load balancer. The application experiences heavy usage during an 8-hour period each business day. Application usage is moderate and steady overnight. Application usage is low during weekends. The company wants to minimize its EC2 costs without affecting the availability of the application. Which solution will meet these requirements?**
- A. Option A
- B. Use reserved instances for the baseline level of usag ✅
- C. Option C
- D. CloudWatch logs plus S3 life cycle policies. Life cycle policies apply to S3 objects, not CloudWatch logs.

---

**16. A company has a service that produces event data. The company wants to use AWS to process the event data as it is received. The data is written in a specific order that must be maintained throughout processing. The company wants to implement a solution that minimizes operational overhead. How should a solutions architect accomplish this?**
- A. Create an Amazon simple Q service vo to hold messages. set up an AWS ✅
- B. SNS plus
- C. SQS standard Q plus lambda. Standard Q's offer high throughput, but only at least once delivery and best effort ordering. This risks breaking the required strict order.
- D. SNS plus SQS subscriber. This still doesn't solve the ordering requirement since SNS does not maintain order when distributing messages.

---

**17. A company is migrating an application from on premises servers to Amazon EC2 instances. As part of the migration design requirements, a solutions architect must implement infrastructure metric alarms. The company does not need to take action if CPU utilization increases to more than 50% for a short burst of time. However, if the CPU utilization increases to more than 50% and read IOPS on the disk are high at the same time, the company needs to act as soon as possible. The solutions architect also must reduce false alarms. What should the solutions architect do to meet these requirements?**
- A. Create Amazon Cloud Watch composite alarms where possibl ✅
- B. CloudWatch dashboards. Dashboards only visualize metrics. They don't generate alarms or automate notifications.
- C. CloudWatch synthetics canaries. Canaries are used to test endpoints and API availability, not to correlate infrastructure metrics like CPU and IOPS.
- D. Single CloudWatch metric alarms with multiple thresholds. Metric alarms only evaluate one metric at a time. You cannot set a condition that checks CPU and IOPS together without using a composite alarm.

---

**18. A company uses a three- tier web application to provide training to new employees. The application is accessed for only 12 hours every day. The company is using an Amazon RDS for MySQL DB instance to store information and wants to minimize costs. What should a solutions architect do to meet these requirements?**
- A. Option A
- B. Option B
- C. Option C
- D. Create AWS ✅

---

**19. A company sells ringtones created from clips of popular songs. The files containing the ringtones are stored in Amazon S3 standard and are at least 1 to8 KB in size. The company has millions of files, but downloads are infrequent for ringtones older than 90 days. The company needs to save money on storage while keeping the most access files readily available for its users. Which action should the company take to meet these requirements most cost-ffectively?**
- A. Option A
- B. S3 intelligent taring.
- C. S3 inventory plus manual management. S3 inventory is for reporting and tracking objects, not for automatic peering. Life cycle policies are the correct way to transition storage classes.
- D. Implement an S3 life cycle policy that moves the objects from S3 standard to S3 standard infrequent access after 90 days. Since ringtones are frequently accessed only within the first 90 days, keeping them in S3 standard initially ensures performanc ✅

---

**20. A company needs to save the results from a medical trial to an Amazon S3 repository. The repository must allow a few scientists to add new files and must restrict all other users to read only access. No users can have the ability to modify or delete any files in the repository. The company must keep every file in the repository for a minimum of one year after its creation date. Which solution will meet these requirements?**
- A. Option A
- B. Use S3 object lock in compliance mode with a retention period of 365 days. S3 object lock in compliance mode enforces worm protection. No user, not even the root user, can modify or delete objects until the retention period expires. Setting the retention period to 365 days ensures that every file is kept for at least one year. Scientists can still upload new files and all other users can be restricted to read only through bucket AM policies. Why view the other options are incorrect? A object lock in governance mod ✅
- C. AM role plus bucket policy. AM restrictions alone cannot guarantee immutability. An administrator with sufficient privileges could still change the policy and delete objects.
- D. 

---

**21. A large media company hosts a web application on AWS. The company wants to start caching confidential media files so that users around the world will have reliable access to the files. The content is stored in Amazon S3 buckets. The company must deliver the content quickly regardless of where the requests originate geographically. Which solution will meet these requirements?**
- A. AWS data sync.
- B. Option B
- C. Deploy Amazon CloudFront to connect the S3 buckets to CloudFront edge servers. CloudFront caches content at edge locations worldwide, reducing latency and improving reliability for global users. It integrates natively with S3 and supports secure delivery of confidential content through signed URLs or signed cookies. This meets both the performance and confidentiality requirements. ✅
- D. Amazon SQS.

---

**22. A solutions architect is optimizing a website for an upcoming musical event. Videos of the performances will be streamed in real time and then will be available on demand. The event is expected to attract a global online audience. Which service will improve the performance of both the real-time and ondemand streaming?**
- A. Option A ✅
- B. AWS Global Accelerator. This improves TCP UDP traffic routing with static IPs but does not cache or optimize video streaming performance.
- C. Amazon Route 53. This provides DNS-based routing but does not reduce latency or deliver cached content for streaming.
- D. Amazon S3 transfer acceleration. This speeds up uploads to S3 but is not relevant for video distribution or streaming playback.

---

**23. An e-commerce company hosts its analytics application in the AWS cloud. The application generates about 300 MB of data each month. The data is stored in JSON format. The company is evaluating a disaster recovery solution to back up the data. The data must be accessible in milliseconds if it is needed and the data must be kept for 30 days. Which solution meets these requirements most cost effectively?**
- A. Amazon open search service.
- B. Option B
- C. Amazon F3 standar ✅
- D. Amazon RDS for Postgress SQL.

---

**24. A solution's architect must design a solution that uses Amazon CloudFront with an Amazon S3 origin to store a static website. The company's security policy requires that all website traffic be inspected by AWS WAF. How should the solutions architect comply with these requirements?**
- A. Option A
- B. CloudFront forwarding requests to WAF. W AF is associated directly with CloudFront, not as a forwarding proxy.
- C. Security group for CloudFront IPs. S3 does not use security groups.
- D. Configure Amazon CloudFront and Amazon S3 to use an origin access identity to restrict access to the S3 bucket. Enable AWS WAF on the distribution with an O AI. Only CloudFront can access the S3 bucket directly, ensuring that users cannot bypass CloudFront. AWS WAF is then attached to the CloudFront distribution. So all incoming requests are inspected before reaching the origin. This setup meets the security requirement and enforces WAF inspection on all traffi ✅

---

**25. Organizers for a global event want to put daily reports online as static HTML pages. The pages are expected to generate millions of views from users around the world. The files are stored in an Amazon S3 bucket. A solutions architect has been asked to design an efficient and effective solution. Which action should the solutions architect take to accomplish this?**
- A. Option A
- B. Option B
- C. Route 53 Joe proximity. This provides DNS-based routing but does not cache or accelerate delivery. Latency would still be high for distant users.
- D. Use Amazon CloudFront with the S3 bucket as its origin. CloudFront caches the static HTML pages at edge locations worldwide, ensuring low latency access for millions of global users. This minimizes load on S3 and provides scalability, performance, and cost efficiency. ✅

---

**26. A company runs a production application on a fleet of Amazon EC2 instances. The application reads the data from an Amazon SQSQ and processes the messages in parallel. The message volume is unpredictable and often has intermittent traffic. This application should continually process messages without any downtime. Which solution meets these requirements most cost-ffectively?**
- A. Option A
- B. Option B
- C. Use reserved instances for the baseline capacity and use spot instances to handle additional capacity. Reserved instances cover the predictable baseline at the lowest cost. Spot instances are highly cost-effective for handling variable, bursty, and unpredictable additional workloads. Since the application processes SQL messages in parallel and is fault tolerant, spot interruptions can be tolerated making this the most cost-effective approach. ✅
- D. Option D

---

**27. A security team wants to limit access to specific services or actions in all of the teams AWS accounts. All accounts belong to a large organization in AWS organizations. The solution must be scalable and there must be a single point where permissions can be maintained. What should a solutions architect do to accomplish this?**
- A. Option A
- B. Option B
- C. Cross account roles. Cross account roles manage access between accounts but do not provide centralized control or scalable denial of specific services across all accounts.
- D. Create a service control policy in the root organizational unit to deny access to the services or actions. Service control policies in AWS organizations allow central management of permissions across all accounts in the organization. By applying an SCP at the root OU, you can enforce restrictions on specific services or actions for every account, ensuring scalability and a single point of control. ✅

---

**28. A company is concerned about the security of its public web application due to recent web attacks. The application uses an application load balancer. A solutions architect must reduce the risk of DOS attacks against the application. What should the solutions architect do to meet this requirement?**
- A. Option A
- B. Amazon Macy.
- C. Enable AWS Shield Advanced to prevent attacks. [snorts] AWS Shield Advanced provides enhanced DOS protection for applications running behind an AL ✅
- D. Amazon Guard Duty. This provides threat detection and monitoring but does not prevent or mitigate DOS attacks. It is complimentary but not the right solution here.

---

**29. A company's web application is running on Amazon EC2 instances behind an application load balancer. The company recently changed this policy which now requires the application to be accessed from one specific country only. Which configuration will meet this requirement?**
- A. Option A
- B. Option B
- C. Configure AWS WAF on the application load balancer in a VP ✅
- D. Network ACL on the subnet. Network ACL also filter traffic only by IP address, protocol, and port. They cannot restrict based on geographic location.

---

**30. A solution's architect is creating a new Amazon CloudFront distribution for an application. Some of the information submitted by users is sensitive. The application uses HTTPS but needs another layer of security. The sensitive information should be protected throughout the entire application stack and access to the information should be restricted to certain applications. Which action should the solutions architect take?**
- A. Cloudfront signed URL. This controls access to whole objects but does not provide encryption for sensitive fields.
- B. Cloudfront signed cookie. This also controls access but is used for granting multiple restricted objects through a single cookie. Not for encrypting sensitive data.
- C. Configure a CloudFront field level encryption profil ✅
- D. HTTPS only. This ensures data in transit is encrypted. But this alone does not add another layer of protection for sensitive fields nor restrict decryption to specific applications.

---

**31. A company has a multi-ter application that runs six front-end web servers in an Amazon EC2 autoscaling group in a single availability zone behind an ALB. A solutions architect needs to modify the infrastructure to be highly available without modifying the application. Which architecture should the solutions architect choose that provides high availability?**
- A. Option A
- B. Modify the autoscaling group to use three instances across each of two availability zones. High availability within a region is achieved by distributing resources across multiple availability zones. By splitting the six instances behind the ALB, the application can continue serving traffic even if one a fails without modifying the application itself. ✅
- C. Option C
- D. Roundrobin ALB. The ALB already distributes traffic across targets. Roundrobing configuration alone does not provide multi-AZ redundancy or high availability.

---

**32. An application runs on Amazon EC2 instances in private subnets. The application needs to access an Amazon DynamoDB table. What is the most secure way to access the table while ensuring that the traffic does not leave the AWS network?**
- A. Use a VPC endpoint for Dynamo D ✅
- B. Net gateway in a public subnet. This routes traffic to the internet which does not meet the requirement to keep traffic inside the AWS network.
- C. Net instance in a private subnet. This also requires internet access and is less secure and less scalable than a VPC endpoint.
- D. Internet gateway. This explicitly sends traffic to the public internet which violates the requirement for private access.

---

**33. An entertainment company is using Amazon DynamoDB to store media metadata. The application is read intensive and experiencing delays. The company does not have staff to handle additional operational overhead and needs to improve the performance efficiency of DynamoDB without reconfiguring the application. What should a solutions architect recommend to meet this requirement?**
- A. Option A
- B. Use Amazon DynamoB accelerator. DAX is a fully managed, highly available in-memory cache for Dynamo D ✅
- C. DynamoDB global tables. These provide multi-reion replication for availability and disaster recovery, not performance optimization within a region.
- D. Elastic cache for me cacheed like Reddis.

---

**34. A company wants to migrate its MySQL database from on premises to AWS. The company recently experienced a database outage that significantly impacted the business. To ensure this does not happen again, the company wants a reliable database solution on AWS that minimizes data loss and stores every transaction on at least two nodes. Which solution meets these requirements?**
- A. Option A
- B. Create an Amazon RDS MySQL DB instance with multi-AZ functionality enabled to synchronously replicate the dat ✅
- C. RDS MySQL with cross region read replica. Read replicas replicate asynchronously, so they can introduce replication lag and potential data loss.
- D. EC2 with MySQL plus lambda replication.

---

**35. A company has an AWS account used for software engineering. The AWS account has access to the company's on- premises data center through a pair of AWS Direct Connect connections. All nonVPC traffic routes to the virtual private gateway. A development team recently created an AWS Lambda function through the console. The development team needs to allow the function to access a database that runs in a private subnet in the company's data center. Which solution will meet these requirements?**
- A. Configure the lambda function to run in the VPC with the appropriate security group by attaching the lambda function to the VPC and assigning it to the correct private subnet and security group. The function can use the existing direct connect connection to reach the on- premises databas ✅
- B. Set up a VPN connection.
- C. Update route tables in the VPC.
- D. Elastic IP for

---

**36. A company runs an application using Amazon ECS. The application creates resized versions of an original image and then makes Amazon S3 API calls to store the resized images in Amazon S3. How can a solutions architect ensure that the application has permission to access Amazon S3?**
- A. Update the S3 role in AM. There is no such thing as an S3 role. Permissions must be granted through AM roles tied to ECS tasks or ECS instances.
- B. Create an AM role with S3 permissions and then specify that role as the task ro ARN in the task definition. The correct way to give ECS tasks access to AWS services like S3 is by assigning an AM role to the task definition using task ro ARN. This ensures that containers inherit temporary credentials automatically following the principle of lease privilege without hard-coding credentials. ✅
- C. Security group for ECS to S3. Security groups control network traffic, not AM permissions. S3 access is controlled by AM policies.
- D. AM user with S3 permissions. AM users require static credentials which would need to be stored in the application.

---

**37. A company plans to migrate its Windows-based application to AWS. The application requires a shared Windows file system that can be accessed simultaneously by multiple Amazon EC2 Windows instances deployed across different availability zones. Which solution should a solutions architect recommend?**
- A. Option A
- B. Configure Amazon FSX for Windows file server and mount the FSX file system to each Windows instanc ✅
- C. Amazon EFS. EFS is NFS-based, which is best for Linux workloads. Windows does not natively integrate with NFS in the same way it does with SMB.
- D. Amazon EBS volume. An EBS volume can only be attached to one EC2 instance at a time. It cannot serve as a shared Windows file system across multiple instances.

---

**38. A company has an ordering application that stores customer information in Amazon RDS for MySQL. During regular business hours, employees run one-time queries for reporting purposes. Timeouts are occurring during order processing because the reporting queries are taking a long time to run. The company needs to eliminate the timeouts without preventing employees from performing queries. What should a solutions architect do to meet these requirements?**
- A. Option A ✅
- B. Distribute ordering app to primary and replica. The ordering application must write to the primary DB instance. Writes cannot go to replicas. So this option is invalid.
- C. Migrate to DynamoDB. This would require a major redesign of the application, not necessary when read replica solve the issue efficiently.
- D. Schedule queries for non- peak hours. This restricts employee access to reports during business hours which does not meet the requirement.

---

**39. A company is running a batch application on Amazon EC2 instances. The application consists of a backend with multiple Amazon RDS databases. The application is causing a high number of reads on the databases. A solutions architect must reduce the number of database reads while ensuring high availability. What should the solutions architect do to meet this requirement?**
- A. Option A
- B. Use Amazon Elastic Cache for Reddis. Elastic cache for Reddis provides an in-memory data store that can cache frequently accessed queries and results. This reduces the number of reads on the RDS databases, improves performance and ensures high availability with radius replication and automatic failover. ✅
- C. Route 53 DNS caching. Route 53 handles DNS resolution not application or database query caching. It doesn't reduce database reads. D elastic cache for mem cacheed. Memached provides caching but lacks advanced features like replication persistence and failover that Reddis offers. Reddis is the better choice for high availability and reliability.
- D. Option D

---

**40. A teley marketing company is designing its customer call center functionality on AWS. The company needs a solution that provides multiple speaker recognition and generates transcript files. The company wants to query the transcript files to analyze the business patterns. The transcript files must be stored for seven years for auditing purposes. Which solution will meet these requirements?**
- A. Amazon recognition.
- B. Use Amazon Transcribe for multiple speaker recognition. Use Amazon Athena for transcript file analysis. Amazon transcribe supports automatic speech recognition with multiple speaker identification. The transcripts can be stored in Amazon S3 for long-term retention and Athena can directly query the JSON or text transcripts for analysis without moving the dat ✅
- C. Amazon translate. This provides language translation, not speaker recognition or transcription.
- D. Recognition plus textract. Recognition is for images and videos and text track is for extracting text from documents. Neither handle speech to text transcription or speaker recognition.

---
