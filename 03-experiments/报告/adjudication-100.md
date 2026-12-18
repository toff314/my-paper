# 双人独立标注表（100 条）

> 规则：**不要互相讨论**；每条只需填两栏：冲突类型 + 一句话 gold。
> 冲突类型可选：产品映射错误 / 条件不同 / 事实互斥 / 粒度不同 / 版本不同 / 证据不足 / 问题重解释

| # | 云 | 题目 | 冲突类型（七选一） | 你的 gold（一句话） |
|---|---|---|---|---|
| B-001 | 华为云 | 华为云“禁止使用默认端口”检查项描述信息错误。 | | |
| B-002 | 华为云 | 华为云“配置WAF回源IP（源站服务器部署在ECS）”检查项实现有误。 | | |
| B-003 | 华为云 | 华为云“确保限制RDP的Internet公网访问”检查项未实现。 | | |
| B-004 | 华为云 | 华为云主机扫描未创建扫描器。 | | |
| B-005 | 华为云 | 华为云“确保限制SSH的Internet公网访问”检查项未实现。 | | |
| B-006 | 华为云 | 华为云“ 确保IAM密码每180天或更短时间轮换一次”检查项生效有误。 | | |
| B-007 | 华为云 | 华为云elb存在vpc，应该展示在vpc内部 | | |
| B-008 | 华为云 | 华为云web应用防火墙同步后，未同步资源名称。 | | |
| B-009 | 华为云 | 华为云“ 数据库版本更新到最新版本”检查项实现有误。 | | |
| B-010 | 华为云 | 华为云“DDS数据库实例安全组端口开放检查”检查项修复建议有误。 | | |
| B-011 | 华为云 | 华为云“ 确保安全组不允许源地址0.0.0.0/0访问远程管理端口及高危端口”修复建议需优化。 | | |
| B-012 | 华为云 | 华为云“启用云防火墙CFW功能”检查项实现有误。 | | |
| B-013 | 华为云 | 华为云NoSQL数据库检查项只DDS类型生效，名称建议添加DDS字样。 | | |
| B-014 | 华为云 | 华为云“开启透明数据加密功能”检查项实现有误。 | | |
| B-015 | 华为云 | 华为云“ 确保管理员账号已启用MFA”检查项生效有误。 | | |
| B-016 | 华为云 | 华为云中已删除云防火墙，同步后资产中心未同步删除。 | | |
| B-017 | 华为云 | 华为云 安全组展示在了vpc外面 并且 重叠展示 | | |
| B-018 | 华为云 | 华为云“开启用户登录时日志记录功能”检查项实现有误。 | | |
| B-019 | 华为云 | 华为云“ 确保管理员账号禁用AK/SK”检查项生效有误。 | | |
| B-020 | 华为云 | 华为云“帐号停用策略检查”检查项生效有误。 | | |
| B-021 | 华为云 | 华为云“华为云安全组对所有流量过度纵容”检查项实现有误。 | | |
| B-022 | 华为云 | 华为云中DDS数据库的云服务应统一。 | | |
| B-023 | 华为云 | 华为云“启用ELB监听器的访问控制”检查项实现有误。 | | |
| B-024 | 华为云 | 华为云“确保存储日志的OBS桶为非公开可读”检查项修复建议需优化。 | | |
| B-025 | AWS | AWS云“AWS S3 存储桶可被公开读取"检查项实现有误。 | | |
| B-026 | AWS | AWS云“ AWS EC2实例，创建具有附加策略权限的新组”描述需优化。 | | |
| B-027 | AWS | AWS云“确保RDS实例启用了多AZ部署”实现有误。 | | |
| B-028 | AWS | AWS云“ AWS CloudTrail S3桶使用计划删除的客户托管密钥（CMK）加密”实现有误。 | | |
| B-029 | AWS | AWS云“AWS CloudTrail桶可公开访问”检查项实现有误。 | | |
| B-030 | AWS | AWS集群扫描容器后，VPC详情中整个拓扑图不正确。 | | |
| B-031 | AWS | AWS云“确保S3存储桶用于CloudTrail日志存储”实现有误。 | | |
| B-032 | AWS | aws云 alb和vpc之间存在连线，alb和网络之间存在连线 | | |
| B-033 | AWS | AWS云“AWS 应为拥有控制台密码的所有 IAM 用户启用 MFA”实现有误。 | | |
| B-034 | AWS | 对接管理 aws策略文件中 有部分配置报错 | | |
| B-035 | AWS | AWS云“AWS在根帐户上启用访问密钥”检查项实现有误。 | | |
| B-036 | AWS | AWS云“ AWS 具有管理权限的用户拥有超过90天未使用的活动访问密钥”描述信息需优化。 | | |
| B-037 | AWS | AWS云“AWS 第三方服务账户通过 Lambda 编辑功能传递权限”检查项描述信息需优化。 | | |
| B-038 | AWS | AWS云“AWS IAM 策略不应允许完全的 “*” 管理权限”描述信息需优化。 | | |
| B-039 | AWS | aws 负载均衡alb到主机之间没有连线 | | |
| B-040 | AWS | AWS云“ AWS IAM 策略允许用户通过 `PassRole` 及 Glue 开发终端节点权限进行权限提升”描述信息需优化。 | | |
| B-041 | AWS | AWS云新增安全组相关检查项未实现。 | | |
| B-042 | AWS | aws redis数据库没有同步 | | |
| B-043 | AWS | AWS云“ AWS安全组允许RDP端口上的所有流量（3389）”实现有误。 | | |
| B-044 | AWS | AWS云“AWS 应删除90天未使用的 IAM 用户证书”实现有误。 | | |
| B-045 | AWS | AWS云“AWS S3 存储桶使用策略过度宽松的客户管理密钥（CMK）进行加密“检查项实现有误。 | | |
| B-046 | AWS | AWS云“确保S3存储桶启用了MFA Delete”检查项修复建议需优化。 | | |
| B-047 | AWS | AWS云“AWS S3 存储桶策略未强制要求仅使用 HTTPS 请求"检查项实现有误。 | | |
| B-048 | 阿里云 | 容器资产详情，数据同步有问题 | | |
| B-049 | 阿里云 | 阿里云人工智能配置风险-检查项  用户的模型在线服务EAS存在过度授权 检查结果有问题 | | |
| B-050 | 阿里云 | 阿里云 云资源配置风险 访问策略设置检查结果有问题 | | |
| B-051 | 阿里云 | 阿里云资产拓扑详情中vpc外展示了acl | | |
| B-052 | 阿里云 | 拓扑中公网clb 识别成为内部lb，位置也不对 | | |
| B-053 | 阿里云 | 安全资产，腾讯云，阿里云上 防火墙和waf已经删除，cspm没有同步删除 | | |
| B-054 | 阿里云 | 微软云公网nat没有配置dnat 但是也关联了主机 | | |
| B-055 | 阿里云 | 阿里云windows主机扫描主机风险后，修改主机上webshell文件，再次扫描的风险中存在已经删除的webshell | | |
| B-056 | 阿里云 | 阿里云云资源配置 VPC防火墙云企业网（企业版）IPS白名单检查结果有问题 | | |
| B-057 | 阿里云 | 阿里云 安全资产 云防火墙  vpc边界防火墙没有同步删除 | | |
| B-058 | 阿里云 | 阿里云 云资源配置风险 检查项 回源配置（3.0版本）的修复建议需要细化 | | |
| B-059 | 阿里云 | 安全资产 腾讯云阿里云上防火墙和waf已经释放，cspm上资产没有同步删除 | | |
| B-060 | 阿里云 | 阿里云，云防火墙资产，vpc边界防火墙-基础版已经不支持创建，配置风险中不再展示基础版的检查项 | | |
| B-061 | 阿里云 | 阿里云人工智能配置风险-检查项 用户的大模型服务平台百炼存在过度授权 检查结果有问题 | | |
| B-062 | 阿里云 | 阿里云人工智能配置风险-检查项 角色相关多个检查项 检查结果有问题 | | |
| B-063 | 阿里云 | 阿里云 云身份配置风险   确保不存在root帐户访问密钥 检查结果有问题 | | |
| B-064 | 阿里云 | 阿里云删除集群资产后，资产拓扑中存在集群自动创建的交换机 | | |
| B-065 | 阿里云 | 阿里云 云资源配置风险  开启互联网防护IPS开关检查结果有问题 | | |
| B-066 | 阿里云 | 阿里云 云资源配置 检查项  VPC边界策略设置 检查结果有问题 | | |
| B-067 | 阿里云 | 阿里云 资产中心 云企业网vpc防火墙详情中没有展示acl | | |
| B-068 | 阿里云 | 阿里云 云资源配置风险 检查项 回源配置（3.0版本）结果有问题 | | |
| B-069 | 阿里云 | 阿里云 ai配置 检查项 用户的自然语言处理存在过度授权 检查结果有问题 | | |
| B-070 | 阿里云 | nat 和eip以及主机之间没有连线 | | |
| B-071 | 腾讯云 | 腾讯云 检查项 确保Kubernetes引擎集群的RBAC授权已启用 检查结果 有问题 | | |
| B-072 | 腾讯云 | 腾讯云网关负载均衡没有同步 | | |
| B-073 | 腾讯云 | 腾讯云 云身份配置风险 多个检查项 的修复建议错误 | | |
| B-074 | 腾讯云 | 腾讯云clb 带有vpc识别为外部lb， | | |
| B-075 | 腾讯云 | 腾讯云 云资源配置风险 检查项 腾讯云RDS实例不使用SSL没有扫出来 | | |
| B-076 | 腾讯云 | 腾讯云安全组相关检查项检查有问题 | | |
| B-077 | 腾讯云 | 腾讯云 云资源配置风险   确保用于存储CloudAudit日志的COS不可公开访问有问题 | | |
| B-078 | 腾讯云 | 腾讯云 云资源配置风险   确保COS存储桶的网络访问规则未设置为公共访问有问题 | | |
| B-079 | 腾讯云 | 腾讯云 内网lb配置了弹性ip，拓扑中lb和弹性ip没有连线 | | |
| B-080 | 腾讯云 | 腾讯云 云身份配置风险 检查项 确保不存在root帐户访问密钥有问题 | | |
| B-081 | 腾讯云 | 腾讯云 检查项  确保Kubernetes集群的集群健康检查至少每周触发一次 检查结果 有问题 | | |
| B-082 | 腾讯云 | 腾讯云 云资源配置风险   确保强制安全传输设置为启用 检查结果有问题 | | |
| B-083 | 腾讯云 | 腾讯云 云资源配置风险 NoteBook禁止公网访问 检查结果有问题 | | |
| B-084 | 腾讯云 | 腾讯云 检查项  确保Kubernetes引擎集群的云监控设置为已启用检查结果 有问题 | | |
| B-085 | 腾讯云 | 腾讯云容器资产详情，数据同步有问题 | | |
| B-086 | 腾讯云 | 腾讯云 云身份配置风险 检查项确保90天或更长时间未登录的用户被禁用控制台登录有问题 | | |
| B-087 | 腾讯云 | 负载均衡alb 应该展示在vpc中 | | |
| B-088 | 腾讯云 | 腾讯云 nosql数据库没有公网地址，拓扑图里数据库和互联网之间有连线 | | |
| B-089 | 腾讯云 | 腾讯云 ai资产已经删除，cspm上同步资产后 ai资产没有同步删除 | | |
| B-090 | 腾讯云 | 虚机存在公网ip 但是拓扑图中互联网到主机之间没有连线 | | |
| B-091 | 腾讯云 | 华为云、腾讯云的云身份权限配置风险的检查项过少，不合理。 | | |
| B-092 | 腾讯云 | 腾讯云 云身份权限配置风险子账号api秘钥检查有问题 | | |
| B-093 | 腾讯云 | 腾讯云 安全资产 云防火墙  nat边界防火墙同步有问题 | | |
| B-094 | 腾讯云 | 腾讯云云配置安全组检查有问题 | | |
| B-095 | 腾讯云 | 腾讯云公网弹性IP同步不全 | | |

---

## 逐条原文（供判断，已脱敏）

### B-001｜华为云｜描述信息?

**问题**：华为云“禁止使用默认端口”检查项描述信息错误。

**声明**：
- (修复) 「禁止使用默认端口」描述信息错误（policy_id [ID]）
- (修复) 描述写「MongoDB 的默认端口是 27017」，华为云文档数据库服务 DDS 的默认端口是 8635
- (修复) 中文描述改为「DDS默认端口是8635，使用默认端口容易被监听，存在安全隐患
- (修复) 新增元数据用例断言描述含 8635 且不再出现 27017

**冲突类型**：________   **一句话 gold**：________

### B-002｜华为云｜实现有误

**问题**：华为云“配置WAF回源IP（源站服务器部署在ECS）”检查项实现有误。

**声明**：
- (根因) 本单包含两个问题，第 2 个是「一会通过一会不通过」的来源： *1. 判定遗漏 IPv6 回源段（与截图一致）* waf_back_to_origin_ip_ecs 原实现用 some item in source_ip_config.source_ip / some waf_ip_cidr in item.ips，只要求*任意一个*回源网段被放通，且只校验 ethertype == "IPv4" 的规则
- (根因) 而 WAF 回源IP 是 IPv4/IPv6 混合（附件 describe_waf.json 中 [IP]/24 与 2405:f080:410:9f0::/60 同属一个条目），安全组只按 80 端口放通了 3 个 IPv4 段、未放通 IPv6 段（IPv6 入方向规则是「源地址为本安全组」，remote_ip_prefix 为空，不构成放通），检查项仍然通过
- (根因) 跨服务依赖未采集，导致「全量扫描未通过 / 点击验证变成通过」* 调用链：PUT /v1/risks/configs/rules/check → benchmarkRulesService.Check → ciemRiskService.VerifySingleResourceRule → anyaysizeW
- (修复) ） *rego* configs/rego/cspm_rules/huawei/waf.rego： * ECS 变体改为要求 WAF *全部*回源网段（IPv4 与 IPv6）都被安全组入方向放通且端口匹配：新增 waf_back_to_origin_cidrs（汇总回源网段）、ecs_sg_allows_waf_cidr（单段需被某条规则覆盖，ethertype 与地址族一致）、cidr_ethertype
- (修复) ELB 变体同源修复（elb_access_control_allows_waf 同样要求全部回源网段被监听器白名单覆盖）
- (修复) ECS 变体新增 ecs_security_groups_collected 前置：ECS 引用的安全组数据未采集时不判定，避免误报「未通过」
- (修复) h3. 验证 * 真实数据（工单附件 describe_waf.json / list_servers.json / security_groups.json）： ** 修复前 waf_back_to_origin_ip_ecs 不命中（＝工单中的「检查项还是通过了」），修复后命中（未通过，因 IPv6 回源段未被放通）
- (修复) 「全量扫描 vs 单条验证」复现：全量输入（waf+elb）命中＝未通过、单条验证输入（仅

**冲突类型**：________   **一句话 gold**：________

### B-003｜华为云｜检查结果

**问题**：华为云“确保限制RDP的Internet公网访问”检查项未实现。

**声明**：
- (根因) （configs/rego/cspm_rules/huawei/vpc.rego） # 规则要求 protocol == "tcp"，而 huawei 的全放通规则为 protocol="any"
- (根因) # 端口取的是 source_port，但 ACL 入方向被访问的服务端口在 destination_port
- (根因) # 端口为空字符串（表示全部端口）时不会被任何端口匹配命中
- (根因) 修复* * 三个 ACL 入方向检查统一改用目的端口，并新增公共判定：acl_protocol_allows_tcp（tcp/any/all/空 均视为可承载 TCP）、acl_port_covers（空 / any / all = 全部端口，支持单端口、端口范围与逗号分隔列表）
- (根因) 同文件的 huawei_acl_dangerous_ports_open 存在完全相同的问题，一并修复
- (根因) 验证* * 附件用例命中：huawei_acl_rdp_internet_access → vpc-default（修复前为空）
- (根因) vpc-default 的 ACL 亦正确命中 RDP 与高危端口检查
- (根因) 新增回归测试覆盖协议 / 目的端口 / 源地址判定矩阵（any+全部端口、范围含

**冲突类型**：________   **一句话 gold**：________

### B-004｜华为云｜other

**问题**：华为云主机扫描未创建扫描器。

**声明**：
- (根因) 已定位 ⚠️ h3. 现象 华为云主机扫描未创建扫描器，扫描进度一直停留在 1%
- (修复) 方案 当华为云的 VPC CIDR 不是 [IP]/20 时，应基于实际 VPC CIDR 动态计算子网 CIDR，而非使用硬编码 SUBNET_CIDR_BLOCKS
- (修复) h3. 下一步 # 编写测试用例覆盖此场景 # 修复子网 CIDR 计算逻辑 # 验证修复 h2. 问题已解决 ✅ h3. 根本原因 华为云 create_agentless_vswitch job 对子网 CIDR 使用硬编码 SUBNET_CIDR_BLOCKS（基于 [IP]/20），当用户已有 VPC CIDR 为 [IP]/16 时，子网 [IP]/25 不在 VPC 范围内，华为云 CreateSubnet API 报 VPC.0203 错误
- (修复) 同时 VpcCidrBlock 参数在 VPC 发现路径中未被正确传递（为空字符串）
- (修复) 两次 QA 扫描任务（task_group_log ID 75 和 78）均因此失败
- (修复) h3. 修复方案 _1. 新增 computeSubnetCidr 函数_ 根据实际 VPC CIDR 动态计算华为云子网 CIDR（偏移第三段 octet + zone index），空/无效 VPC CIDR 回退到硬编码 SUBNET_CIDR

**冲突类型**：________   **一句话 gold**：________

### B-005｜华为云｜检查结果

**问题**：华为云“确保限制SSH的Internet公网访问”检查项未实现。

**声明**：
- (根因) （configs/rego/cspm_rules/huawei/vpc.rego） # 规则要求 protocol == "tcp"，而 huawei 的全放通规则为 protocol="any"
- (根因) # 端口取的是 source_port，但 ACL 入方向被访问的服务端口在 destination_port
- (根因) # 端口为空字符串（表示全部端口）时不会被任何端口匹配命中
- (根因) 修复* * 三个 ACL 入方向检查统一改用目的端口，并新增公共判定：acl_protocol_allows_tcp（tcp/any/all/空 均视为可承载 TCP）、acl_port_covers（空 / any / all = 全部端口，支持单端口、端口范围与逗号分隔列表）
- (根因) 同文件的 huawei_acl_dangerous_ports_open 存在完全相同的问题，一并修复
- (根因) 验证* * 附件用例命中：huawei_acl_ssh_internet_access → vpc-default（修复前为空）
- (根因) vpc-default 的 ACL 亦正确命中 RDP 与高危端口检查
- (根因) 新增回归测试覆盖协议 / 目的端口 / 源地址判定矩阵（any+全部端口、范围含

**冲突类型**：________   **一句话 gold**：________

### B-006｜华为云｜实现有误

**问题**：华为云“ 确保IAM密码每180天或更短时间轮换一次”检查项生效有误。

**声明**：
- (根因) configs/rego/ciem_rules/huawei/iam.rego 的 password_expiry_violation（检查项「确保IAM密码每180天或更短时间轮换一次」）基准值 baseline_password_validity_max 误写为 90，与检查项要求（180 天或更短）不一致
- (根因) 修复建议与策略描述均要求 180 天，配置 180/179 天时被 > 90 命中，误判为不通过
- (修复) 建议与策略描述均要求 180 天，配置 180/179 天时被 > 90 命中，误判为不通过

**冲突类型**：________   **一句话 gold**：________

### B-007｜华为云｜other

**问题**：华为云elb存在vpc，应该展示在vpc内部

**声明**：
- (根因) h4. 修复方案（CSPMPROD-3228） buildCloudLoadBalancerRelationSets 中增加 EIP 守卫： if item.PubliclyAccessible && !hasEip { 才创建 Internet→LB ROUTED_TO 边 当 ELB 已有 EIP 地址（Vips 中有 Id != "" 的条目）时，跳过 Internet→LB 直连边创建
- (根因) 流量路径应为 Internet→EIP→LB
- (修复) h4. 修复方案（CSPMPROD-3228） buildCloudLoadBalancerRelationSets 中增加 EIP 守卫： if item.PubliclyAccessible && !hasEip { 才创建 Internet→LB ROUTED_TO 边 当 ELB 已有 EIP 地址（Vips 中有 Id != "" 的条目）时，跳过 Internet→LB 直连边创建
- (修复) 流量路径应为 Internet→EIP

**冲突类型**：________   **一句话 gold**：________

### B-008｜华为云｜other

**问题**：华为云web应用防火墙同步后，未同步资源名称。

**声明**：
- (根因) 与修复（同 3503）： h1. 问题模块：platform/app/services/service_cloud_waf.go:94 h1. 根本原因：同步落库时资源名称被硬编码为实例 ID（ins.InstanceId），丢弃了 provider 已下发的实例名 ins.Name（华为云独享引擎 instance_name，即控制台「实例名」）
- (根因) h1. 修复方案：Name: utils.DefaultStr(ins.Name, ins.InstanceId)，云侧无名称时回退实例 ID
- (根因) 并补充回归测试 Test_SyncCloudWafs_UsesInstanceName / Test_SyncCloudWafs_FallsBackToInstanceIDWhenNameEmpty
- (根因) h1. 验证：go build ./... 与相关单测通过，lint 改动文件无新增告警
- (修复) （同 3503）： h1. 问题模块：platform/app/services/service_cloud_waf.go:94 h1. 根本原因：同步落库时资源名称被硬编码为实例 ID（ins.InstanceId），丢弃了 provider 已下发的实例名 ins.Name（华为云独享引擎 instance_name，即控制台「实例名」）
- (修复) h1. 修复方案：Name: utils.DefaultStr(ins.Name, ins.InstanceId)，云侧无名称时回退实例 ID
- (修复) 并补充回归测试 Test_SyncCloudWafs_UsesInstanceName / Test_SyncCloudWafs_FallsBackToInstanceIDWhenNameEmpty
- (修复) h1. 验证：go build ./... 与相关单测通过，lint 改动文件无新增告警

**冲突类型**：________   **一句话 gold**：________

### B-009｜华为云｜实现有误

**问题**：华为云“ 数据库版本更新到最新版本”检查项实现有误。

**声明**：
- (根因) _：检查项「数据库版本更新到最新版本」原实现按硬编码的 PostgreSQL EOL 主版本（9.5/9.6/10）判断，既不覆盖后续 EOL 版本，也不会提示存在可升级的小版本（补丁）
- (根因) _修复_：改为调用华为云「查询小版本号」接口（ListSmallVersion），获取可升级到的小版本列表
- (根因) provider 侧：internal/pkg/cloudsdk/huawei/rds/list_instances.go 采集 RDS 实例时，对 PostgreSQL 实例以当前版本调用 ListSmallVersion，结果落库到 content.small_versions（该接口仅支持 PostgreSQL）
- (根因) 规则侧：huawei_rds_postgresql_version_upgradable 判据改为 small_versions.data_stores 非空 —— 存在可升级的小版本即判「未通过」
- (根因) _改动文件_：configs/rego/cspm_rules/huawei/rds.rego、configs/benchmarks/cspm.rules.yaml、platform/app/services/service_huawei_rds_test.go（新增）、cspm-provider inte
- (修复) _（cspm release/3.2.0 提交 9bc264cc1
- (修复) cspm-provider release/3.2.0 提交 a5837185） _根因_：检查项「数据库版本更新到最新版本」原实现按硬编码的 PostgreSQL EOL 主版本（9.5/9.6/10）判断，既不覆盖后续 EOL 版本，也不会提示存在可升级的小版本（补丁）
- (修复) _修复_：改为调用华为云「查询小版本号」接口（ListSmallVersion），获取可升级到的小版本列表

**冲突类型**：________   **一句话 gold**：________

### B-010｜华为云｜修复建议

**问题**：华为云“DDS数据库实例安全组端口开放检查”检查项修复建议有误。

**声明**：
- (根因) 检查项 1042「DDS数据库实例安全组端口开放检查」的修复建议被误写为「进入实例基本信息页 → 网络信息 → 在『数据库端口』处单击，修改数据库端口」，与本检查项（实例所关联安全组入方向规则的开放范围是否超过使用范围）无关，会引导用户去改数据库端口而不是收敛安全组规则（截图红框处）
- (根因) 同源问题：华为私有云「DDS数据库实例安全组端口开放检查」(policy_id [ID]) 修复建议文案完全相同
- (根因) h3. 解决办法 configs/benchmarks/cspm.rules.yaml 修正上述两条检查项的中英文修复建议： * 在实例详情页左侧导航栏进入「连接管理 → 安全组规则」，查看实例所关联安全组的入方向规则
- (根因) 删除或修改开放范围过大的规则（例如方向为入方向、端口为 1~65535 或源地址为 [IP]/0 的规则），仅开放业务必需的端口
- (根因) 与同类检查项「RDS数据库实例安全组端口开放检查」(policy_id 1049) 的修复口径保持一致
- (根因) > 「禁止使用默认端口」类检查项的「修改数据库端口」建议属于正确引导，未改动
- (根因) h3. 验证 新增回归用例 Test_SecurityGroupPortCheckRemediation：校验所有「安全组端口开放检查」类检查项的修复建议
- (修复) 建议被误写为「进入实例基本信息页 → 网络信息 → 在『数据库端口』处单击，修改数据库端口」，与本检查项（实例所关联安全组入方向规则的开放范围是否超过使用范围）无关，会引导用户去改数据库端口而不是收敛安全组规则（截图红框处）

**冲突类型**：________   **一句话 gold**：________

### B-011｜华为云｜修复建议

**问题**：华为云“ 确保安全组不允许源地址0.0.0.0/0访问远程管理端口及高危端口”修复建议需优化。

**声明**：
- (修复) 并推送（cf60e4c0a，release/3.2.0）* *问题* 修复建议只有两句「选择虚拟私有云VPC」「修改安全组入方向规则，配置协议端口」，没有说明进入哪个页面、 改哪些规则、改成什么，也没列出检查项实际覆盖的端口
- (修复) 修复*（configs/benchmarks/cspm.rules.yaml，中英文同步） 改为可操作步骤：VPC → 访问控制 > 安全组 → 目标安全组 → 入方向规则，定位源地址 [IP]/0（或 ::/0） 且端口范围包含下列端口的规则： * 高危端口：20、21、135、137、138、139、445、389、593、1025
- (修复) 远程管理端口：23、177、513、4899、5900、5901、6000-6063
- (修复) 把这些规则的源地址改为可信网段（堡垒机 / VPN / 专线），业务不再需要对外开放时直接删除
- (修复) 并说明临时开放时 应收窄端口范围、用完及时回收
- (修复) 验证*：yaml 全量解析通过（1613 条）

**冲突类型**：________   **一句话 gold**：________

### B-012｜华为云｜实现有误

**问题**：华为云“启用云防火墙CFW功能”检查项实现有误。

**声明**：
- (根因) cfw_protection_enabled 要求 auto_protect_status.status == 1，而该字段是「*新增 EIP 自动防护*」开关（SDK：FirewallStatusVo.Status，1=开启新增eip自动防护），不是 CFW 是否启用
- (根因) 现场 CFW 运行中、EIP 1/1 已防护，只因没打开这个开关就被判未通过（即「打开自动防护才通过」）
- (根因) 修复* configs/rego/cspm_rules/huawei/firewall.rego：改为判定「防火墙实例存在且运行中（GetFirewallInstanceResponseRecord.Status=2）」且「EIP 全部为防护中（EipResource.Status=0
- (根因) 无 eips 列表时用 eip_un_protected==0 兜底）」，不再看自动防护开关
- (根因) 验证* 用 provider 真实 CFW fixture（internal/pkg/cloudsdk/huawei/raw/describe_cfw.json：status=2、EIP 1/1 已防护、自动防护关闭）求值不再命中
- (根因) 新增 4 组用例（运行中+全防护→通过、存在未防护 EIP→未通过、实例未运行→未通过、eips 缺失兜底）
- (修复) 并推送（43673d345，release/3.2.0）* *根因* cfw_protection_enabled 要求 auto_protect_status.status == 1，而该字段是「*新增 EIP 自动防护*」开关（SDK：FirewallStatusVo.Status，1=开启新增eip自动防护），不是 CFW 是否启用
- (修复) 现场 CFW 运行中、EIP 1/1 已防护，只因没打开这个开关就被判未通过（即「打开自动防护才通过」）

**冲突类型**：________   **一句话 gold**：________

### B-013｜华为云｜检查结果

**问题**：华为云NoSQL数据库检查项只DDS类型生效，名称建议添加DDS字样。

**声明**：
- (修复) 「NoSQL 检查项只对 DDS 生效但名称未带 DDS 字样」
- (修复) 8 条只对 DDS 生效的检查项名称统一加 DDS 前缀——DDS数据库开启加密通信、DDS数据库开启审计日志、DDS数据库限制最大连接数、DDS数据库关闭脚本运行功能、DDS数据库开启备份功能设置合理的备份策略、DDS数据库设置秒级监控和告警规则、DDS数据库禁止使用默认端口、DDS数据库开启磁盘加密
- (修复) 英文名称原本已含 for DDS，未改动
- (修复) 新增元数据用例断言上述 8 条名称均以「DDS」开头（configs/benchmarks/cspm.rules.yaml）

**冲突类型**：________   **一句话 gold**：________

### B-014｜华为云｜实现有误

**问题**：华为云“开启透明数据加密功能”检查项实现有误。

**声明**：
- (根因) _：华为云 ShowTdeStatus（查询 TDE 状态）仅部分引擎支持，PostgreSQL 调用返回 403「Operation not allowed by the DB engine」，provider 落库为空结构（content.tde_status 为空对象/缺失）
- (根因) 原判据 tde_status != "open" 使所有 PostgreSQL 实例恒判「未通过」（误报）
- (根因) _修复_：huawei_rds_tde_disabled 增加前置判定 —— 仅当成功取到 TDE 状态（取值非空）时才判定
- (根因) 取不到状态（引擎不支持/采集失败）不判「未通过」
- (根因) _改动文件_：configs/rego/cspm_rules/huawei/rds.rego、platform/app/services/service_huawei_rds_test.go（新增回归用例）
- (根因) _验证_：真实调用 ShowTdeStatus 复现 PostgreSQL 403、MySQL 返回 tde_status=open
- (根因) 回归用例覆盖「PostgreSQL 空状态/无字段不命中」「MySQL open 不命中」「MySQL closed 命中」
- (根因) _生效前置_：随 platform 镜像部署

**冲突类型**：________   **一句话 gold**：________

### B-015｜华为云｜实现有误

**问题**：华为云“ 确保管理员账号已启用MFA”检查项生效有误。

**声明**：
- (根因) account 资源代表主账号（管理员账号），但 provider 用 ShowUserLoginProtect(UserId=<domainId>) 探测主账号 MFA
- (根因) 该接口要求 IAM 用户 ID，传 domainId 返回 403 IAM.0002 You are not authorized
- (根因) 代码吞掉错误后恒定回落为 root_mfa_enabled=false，因此无论是否绑定虚拟MFA，「确保管理员账号已启用MFA」都判为未通过
- (根因) h3. 解决办法 cspm-provider internal/pkg/cloudsdk/huawei/iam/account_summary.go：主账号 MFA 改为以下两个来源任一命中即视为已绑定，并按 user_id 区分主账号与 IAM 用户级资源，避免把对接 IAM 用户的 MFA 记到主账号名下： # ListUserMfaDevices 中 user_id 不属于任何 IAM 用户的设备（账号级设备）
- (根因) # ShowUserMfaDevice(domainId) 查到的账号虚拟MFA设备（需对接凭证有对应权限，无权限时按未查询到处理）
- (根因) h3. 验证 * 用真实华为云账号（.env_hw）拉取 account 资源，root_mfa_enab
- (修复) 说明（修复版本 CSPM-3.2.0-U5）* *出错原因* 同 CSPMPROD-3612 的归属问题：provider 把华为云主账号（域拥有者）当成普通 IAM 用户，而主账号绑定的虚拟 MFA 设备 user_id 就是域拥有者自己的用户 ID，被当作 IAM 用户设备过滤掉，account.content.root_mfa_enabled 恒为 false
- (修复) 现场 huawei_input_data.json 中 user 资产已显示域拥有者 guoxian962464 的 mfa_bind_required=true、serial=iam/user/[HASH32]，检查项仍判「未通过」（误报）

**冲突类型**：________   **一句话 gold**：________

### B-016｜华为云｜other

**问题**：华为云中已删除云防火墙，同步后资产中心未同步删除。

**声明**：
- (根因) 与修复 h3. 问题描述 华为云中已删除云防火墙，同步后资产中心未同步删除 —— 已删除的实例一直残留在安全资产列表
- (根因) h3. 根本原因 SyncCloudCfws（以及存在同一缺陷的 SyncCloudWafs）的同步只做「拉取并 upsert 落库」，没有任何清理步骤：云端删掉的实例不会从 cloud_cfws / cloud_wafs 中删除，因此资产列表持续显示已删除资产
- (根因) 平台其他资产（云堡垒机 / OSS / VPC / ECS / ENI / IAM 用户与用户组 …）走的都是「before/after 业务 ID 比对、utils.OnDeletedIDs、SyncRemoval」模式，同为安全资产的云防火墙 ACL、云堡垒机也都有
- (根因) 只有云防火墙实例与云 WAF 实例缺这一段
- (修复) h3. 问题描述 华为云中已删除云防火墙，同步后资产中心未同步删除 —— 已删除的实例一直残留在安全资产列表
- (修复) h3. 根本原因 SyncCloudCfws（以及存在同一缺陷的 SyncCloudWafs）的同步只做「拉取并 upsert 落库」，没有任何清理步骤：云端删掉的实例不会从 cloud_cfws / cloud_wafs 中删除，因此资产列表持续显示已删除资产
- (修复) 平台其他资产（云堡垒机 / OSS / VPC / ECS / ENI / IAM 用户与用户组 …）走的都是「before/after 业务 ID 比对、utils.OnDeletedIDs、SyncRemoval」模式，同为安全资产的云防火墙 ACL、云堡垒机也都有
- (修复) 只有云防火墙实例与云 WAF 实例缺这一段

**冲突类型**：________   **一句话 gold**：________

### B-017｜华为云｜other

**问题**：华为云 安全组展示在了vpc外面 并且 重叠展示

**声明**：
- (根因) _：同 CSPMPROD-3214，CSPMPROD-3200 的 Instance→SG 间接推导逻辑导致无 VPC 的安全组被错误分配 VPC parent
- (根因) 重叠展示是因为无 VPC 的 SG 成为无 parent 节点散落在图中
- (根因) _修复方案_：移除 Instance→SG 间接推导
- (根因) 无 VPC 的 SG 展示在 VPC 外面，有直接 VPC→SG 边的 SG 在 VPC 内
- (根因) _代码已合并_：release/3.1.1 (8662f860c) + release/3.2.0 (e59d9c8ca) h3. 修复确认 代码已修复并合并到 release/3.1.1 + release/3.2.0
- (根因) _修复内容_：同 CSPMPROD-3214，移除 Instance→SG 间接推导逻辑
- (根因) 无 VPC 的华为云安全组展示在 VPC 外面，消除重叠展示
- (根因) _提测版本_：CSPM-3.1.1-U11

**冲突类型**：________   **一句话 gold**：________

### B-018｜华为云｜实现有误

**问题**：华为云“开启用户登录时日志记录功能”检查项实现有误。

**声明**：
- (根因) _：检查项「开启用户登录时日志记录功能」的描述与修复建议要求同时开启 log_connections 与 log_disconnections，但实现只注册了 log_connections 规则：当 log_connections=on 而 log_disconnections=off 时检查项仍显示「通过」（漏报）
- (根因) _修复_：合并为单条规则 huawei_rds_postgresql_login_logging_disabled —— log_connections 或 log_disconnections 任一为 off 即判「未通过」，并同步检查项 rule 绑定
- (根因) _改动文件_：configs/rego/cspm_rules/huawei/rds.rego、configs/benchmarks/cspm.rules.yaml、platform/app/services/service_huawei_rds_test.go（新增用例）
- (根因) _验证_：回归用例覆盖 log_disconnections=off（工单场景）命中、log_connections=off 命中、两项均 on 不命中、MySQL 不适用
- (根因) _生效前置_：规则库变更部分随规则发布生效，无需 provider
- (修复) _（cspm release/3.2.0 提交 9bc264cc1） _根因_：检查项「开启用户登录时日志记录功能」的描述与修复建议要求同时开启 log_connections 与 log_disconnections，但实现只注册了 log_connections 规则：当 log_connections=on 而 log_disconnections=off 时检查项仍显示「通过」（漏报）
- (修复) _修复_：合并为单条规则 huawei_rds_postgresql_login_logging_disabled —— log_connections 或 log_disconnections 任一为 off 即判「未通过」，并同步检查项 rule 绑定
- (修复) _改动文件_：configs/rego/cspm_rules/huawei/rds.rego、configs/benchmarks/cspm.rules.yaml、platform/app/services/service_huawei_rds_test.go（新增用例）

**冲突类型**：________   **一句话 gold**：________

### B-019｜华为云｜实现有误

**问题**：华为云“ 确保管理员账号禁用AK/SK”检查项生效有误。

**声明**：
- (根因) ListPermanentAccessKeys() 不传 UserId 时返回的是「当前认证身份」的永久访问密钥：用 IAM 用户 AK 对接时返回的是该 IAM 用户的密钥，而不是主账号的密钥
- (根因) 且该接口无法按主账号（domainId）查询（传 domainId 直接 404 Could not find user）
- (根因) 因此主账号即使没有访问密钥，「确保管理员账号禁用AK/SK」也会因对接 IAM 用户的密钥被判为未通过
- (根因) h3. 解决办法 cspm-provider internal/pkg/cloudsdk/huawei/iam/account_summary.go：access_keys 只保留 user_id 不属于账号内任何 IAM 用户的主账号（账号级）密钥，排除对接 IAM 用户的密钥
- (根因) h3. 验证 * 用真实华为云账号（.env_hw）拉取 account 资源：修复前 access_keys 为对接 IAM 用户的 2 个 active 密钥
- (根因) 修复后 access_keys=[]（主账号无密钥）→ 检查项通过
- (根因) 新增 account_summary_account_level_test.go 覆盖归属过滤逻辑
- (根因) h3. 变更 * cspm-provider release/3.

**冲突类型**：________   **一句话 gold**：________

### B-020｜华为云｜实现有误

**问题**：华为云“帐号停用策略检查”检查项生效有误。

**声明**：
- (根因) 华为云 ShowUser 对「从未登录过」的用户不输出 last_login_time 字段（字段直接缺失，而不是空串），规则 account_disable_policy 的第 2 条用 user_detail.last_login_time == "" 判断「从未登录」，字段缺失时表达式 undefined，规则永不命中 —— 从未登录且创建超过 90 天的控制台用户漏报
- (根因) 现场 huawei_input_data.json：guoxian01（access_mode=default、enabled=true、create_time=2026-04-17 即 186 天前、无 last_login_time）检查项却判「通过」
- (根因) 解决方案* 两条规则统一用 object.get(..., "") 归一字段缺失与空值，raw/access_mode/enabled 也按缺省值取值
- (根因) 判定口径不变（控制台用户且已启用，超过 90 天未登录或从未登录且创建超过 90 天即未通过，编程访问用户与已停用用户不参与）
- (根因) 验证（现场数据）：修复后仅 guoxian01 命中
- (根因) guoxian-cspm（programmatic）与 guoxian962464（当天登录）不命中
- (根因) 回归用例：Test_HuaweiAccountDisablePolicy_Reported3610（7 个场景
- (修复) 说明（修复版本 CSPM-3.2.0-U5）* *出错原因* 华为云 ShowUser 对「从未登录过」的用户不输出 last_login_time 字段（字段直接缺失，而不是空串），规则 account_disable_policy 的第 2 条用 user_detail.last_login_time == "" 判断「从未登录」，字段缺失时表达式 undefined，规则永不命中 —— 从未登录且创建超过 90 天的控制台用户漏报

**冲突类型**：________   **一句话 gold**：________

### B-021｜华为云｜实现有误

**问题**：华为云“华为云安全组对所有流量过度纵容”检查项实现有误。

**声明**：
- (根因) 上一版只补了「全部端口」，has_overly_permissive_ingress 仍未校验协议，所以「仅放开全部 TCP 端口」也会被判「对所有流量过度纵容」
- (根因) 修复* configs/rego/cspm_rules/huawei/security_group.rego： # 新增 protocol_is_any（华为云 protocol 为空串或 -1 表示任意协议）
- (根因) # 命中条件收紧为：入方向 + 任意协议 + 全部端口（0-0 且无 multiport）+ 源地址 [IP]/0 + action=allow，协议/端口/地址三者同时满足才判未通过
- (根因) 验证* 新增 6 组 rego 用例：任意协议+全部端口+[IP]/0 → 未通过
- (根因) 仅 TCP 全部端口 → 通过
- (根因) 任意协议+仅 22 端口 → 通过
- (根因) multiport 规则 → 通过
- (根因) 生效方式*：rego 随 cspm.bundle.tar.gz 重新打包发布（make bundle），不涉及 provider 契约

**冲突类型**：________   **一句话 gold**：________

### B-022｜华为云｜other

**问题**：华为云中DDS数据库的云服务应统一。

**声明**：
- (根因) 华为云 DDS 检查项的「云服务」列不统一：4 条既有 DDS 检查项（dds_security_group_port_check 等，asset_type=nosql）显示「NoSQL数据库」，而后续新增的 8 条 DDS 检查项（dds_ssl_check、huawei_dds_default_port_used 等）asset_type 写成 dds，列表显示为「dds」

**冲突类型**：________   **一句话 gold**：________

### B-023｜华为云｜实现有误

**问题**：华为云“启用ELB监听器的访问控制”检查项实现有误。

**声明**：
- (根因) ：监听器停用（admin_state_up=false）时访问控制不生效，原实现只看 ipgroup.enable_ipgroup，导致「停用监听器 + 白名单/黑名单」仍判定通过（工单不合理项）
- (根因) 修复*：huawei_elb_listener_access_control_disabled 改为「任一监听器不满足 已启用 + 访问控制白名单/黑名单生效 → 命中」
- (根因) 无监听器时不命中（与工单一致）
- (根因) 回归用例*：platform/app/services/service_huawei_elb_test.go（含 无监听器 / 允许所有IP / 白·黑名单 / 停用监听器 场景）
- (修复) （CSPM-3.2.0-U3）* —— configs/rego/cspm_rules/huawei/elb.rego *根因*：监听器停用（admin_state_up=false）时访问控制不生效，原实现只看 ipgroup.enable_ipgroup，导致「停用监听器 + 白名单/黑名单」仍判定通过（工单不合理项）
- (修复) 修复*：huawei_elb_listener_access_control_disabled 改为「任一监听器不满足 已启用 + 访问控制白名单/黑名单生效 → 命中」
- (修复) 无监听器时不命中（与工单一致）
- (修复) 回归用例*：platform/app/services/service_huawei_elb_test.go（含 无监听器 / 允许所有IP / 白·黑名单 / 停用监听器 场景）

**冲突类型**：________   **一句话 gold**：________

### B-024｜华为云｜修复建议

**问题**：华为云“确保存储日志的OBS桶为非公开可读”检查项修复建议需优化。

**声明**：
- (修复) 建议（policy_id [ID]）
- (修复) 原步骤让用户「点击'存储服务'列的桶名称」，控制台该列不可点击，且缺少「权限控制 > 桶ACL」的实际路径
- (修复) 重写为 4 步——1) 登录管理控制台，选择「管理与部署>云审计服务CTS」
- (修复) ) 左侧导航栏单击「追踪器」，在追踪器列表的「存储服务」列查看日志转储的目标OBS桶名称
- (修复) ) 登录对象存储服务OBS控制台，桶列表单击该桶名称进入桶概览页
- (修复) ) 左侧导航栏单击「权限控制>桶ACL」，将「公共权限」设为「私有」，若「用户权限」中存在「匿名用户」删除其读/写权限后保存
- (修复) 新增元数据用例断言新步骤包含关键路径

**冲突类型**：________   **一句话 gold**：________

### B-025｜AWS｜实现有误

**问题**：AWS云“AWS S3 存储桶可被公开读取"检查项实现有误。

**声明**：
- (根因) ACL 分支误加了账号级 RestrictPublicBuckets 的前置判断：桶级 ignorePublicAcls 未开启、ACL 已授予 AllUsers/AuthenticatedUsers 读取权限，但账号级开启了 RestrictPublicBuckets 的桶会被漏判为通过
- (根因) h3. 生效方式 rego 打包在 cspm.bundle.tar.gz（make bundle 上传 3.2.0/，运行时下载到 /opt/cspm/configs/rules/），需随发布重新打包后生效
- (根因) 不涉及 provider proto 契约，无需打 tag
- (根因) h3. 验证 新增回归用例 platform/app/services/service_aws_s3_reporter_3547_3554_rego_verify_test.go（按 rql 口径构造桶/接入点数据逐条断言），并复跑工单附件真实数据用例
- (修复) 并提交：570325c7f（release/3.2.0）* h3. 修复 ACL 分支按 判定口径按 configs/benchmarks/cspm.rules.yaml 中该检查项的 rql 对齐
- (修复) 只依据 ignorePublicAcls 的桶级/账号级有效值（三选一）判定，去掉原实现额外要求的「账号级 RestrictPublicBuckets 未开启」前置条件
- (修复) 账号级 ignorePublicAcls=true（公共 ACL 被忽略）时不再命中
- (修复) 已提交 570325c7f 并推送 release/3.2.0

**冲突类型**：________   **一句话 gold**：________

### B-026｜AWS｜描述信息?

**问题**：AWS云“ AWS EC2实例，创建具有附加策略权限的新组”描述需优化。

**声明**：
- (修复)  * 英文：With access to 'iam:CreateGroup', 'iam:AttachGroupPolicy' permissions, … *同类问题排查*（按各自 rql 的动作列表逐条核对，共 5 处，一并修复）： || 规则 || 问题 || | ec2_instance_group_create_attach_policy | 中文残留 ASCII 引号、英文缺起始引号（本单） | | ec2_insta

**冲突类型**：________   **一句话 gold**：________

### B-027｜AWS｜实现有误

**问题**：AWS云“确保RDS实例启用了多AZ部署”实现有误。

**声明**：
- (修复) 提交：7b48c932c（release/3.2.0，已推送远程） *问题原因*：AWS「确保RDS实例启用了多AZ部署」检查项的元数据 rule 写成 cis_aws_database_1_6，而 rego 中并不存在该规则（已有实现为 cspm_rules/aws/rds.rego 的 rds_no_secondary_availability_zone）
- (修复) 平台按 data.cspm_rules.aws.rds.<rule> 求值时解析不到规则，规则从不执行，检查项恒为「通过 / 影响云资源 0」，无法发现未开启多可用区的实例
- (修复) 修复内容*（configs/benchmarks/cspm.rules.yaml）：该检查项 rule 由 cis_aws_database_1_6 改为已有实现 rds_no_secondary_availability_zone（SecondaryAvailabilityZone 为空即未开启多可用区）
- (修复) 回归用例*：platform/app/services/service_reporter_3560_3561_3564_rego_verify_test.go（含元数据绑定与规则判定）

**冲突类型**：________   **一句话 gold**：________

### B-028｜AWS｜实现有误

**问题**：AWS云“ AWS CloudTrail S3桶使用计划删除的客户托管密钥（CMK）加密”实现有误。

**声明**：
- (根因) 实现与 rql 一致：需同时满足 CloudTrail 桶 + 使用「待删除（PendingDeletion）的客户托管密钥」加密
- (根因) 工单现场仅把桶的加密密钥排期删除，未建立 CloudTrail 跟踪关联，因此不命中
- (根因) h3. 生效方式 rego 打包在 cspm.bundle.tar.gz（make bundle 上传 3.2.0/，运行时下载到 /opt/cspm/configs/rules/），需随发布重新打包后生效
- (根因) 不涉及 provider proto 契约，无需打 tag
- (根因) h3. 验证 新增回归用例 platform/app/services/service_aws_s3_reporter_3547_3554_rego_verify_test.go（按 rql 口径构造桶/接入点数据逐条断言），并复跑工单附件真实数据用例
- (修复) 并提交：570325c7f（release/3.2.0）* h3. 修复 按 判定口径按 configs/benchmarks/cspm.rules.yaml 中该检查项的 rql 对齐
- (修复) 对齐关联口径（sseAlgorithm contains aws:kms、kmsMasterKeyID contains keyArn、keyState contains PendingDeletion）并补充用例
- (修复) 该检查项按规则定义仅针对「CloudTrail 跟踪所使用的 S3 桶」（rql 含 aws-cloudtrail-describe-trails 关联）

**冲突类型**：________   **一句话 gold**：________

### B-029｜AWS｜实现有误

**问题**：AWS云“AWS CloudTrail桶可公开访问”检查项实现有误。

**声明**：
- (根因) 现象：AWS CloudTrail 日志桶在「AWS CloudTrail桶可公开访问」检查项上不反映实际配置（helper 未修好前该检查项恒判通过）
- (根因) 根因一（同源）：provider 的 aws.audit.DescribeTrails 返回的 JSON 键是 trail（service_code 也是 trail），而 is_cloudtrail_bucket 只读 actiontrail（阿里云口径键名）→ CloudTrail 桶关联恒为 false，检查项恒判通过（已随 CSPMPROD-3554 修复）
- (根因) 根因二：判定逻辑与检查项原始动态规则（rql）不一致
- (根因) 原实现复用的 is_s3_publicly_accessible： * 把「账号级阻止公共访问配置缺失」直接当成未阻断，导致 RestrictPublicBuckets=true（桶级已开启限制公共桶）的桶被误报为公开
- (根因) 用 AuthenticatedUsers（已认证用户，非匿名）判定公开，与「任意已认证用户可访问」检查项重复统计
- (根因) h3. 修复 按 rql 三分支重写（只针对 CloudTrail 日志桶）： # 桶级与账号级「阻止公共访问」配置都不存在时，ACL 含 AllUsers 或 PolicyStatus.IsPublic 即算公开
- (根因) # ACL 含 AllUsers，且「忽略公共
- (修复) 根因二：判定逻辑与检查项原始动态规则（rql）不一致

**冲突类型**：________   **一句话 gold**：________

### B-030｜AWS｜other

**问题**：AWS集群扫描容器后，VPC详情中整个拓扑图不正确。

**声明**：
- (根因) 分析 经过代码定位，该问题的根因是 *VPC 拓扑图的 Cypher 查询中，KubeCluster 的 OPTIONAL MATCH 展开条件缺少对容器子资源的过滤，导致扫描容器后容器相关子节点（KubeNamespace 等）意外出现在 VPC 拓扑图中，破坏了 VPC 的层级结构*

**冲突类型**：________   **一句话 gold**：________

### B-031｜AWS｜实现有误

**问题**：AWS云“确保S3存储桶用于CloudTrail日志存储”实现有误。

**声明**：
- (根因) _：aws/trail.rego 的 cloud_not_use_s3 用 s3.content.kms.Rules[i].BucketKeyEnabled == false 和 s3.content.policy == null 判断，而这两个字段在「桶未配置加密」「桶没有访问策略」时是缺失的 —— Rego 里字段缺失使表达式未定义，规则不命中，于是这类日志桶被判为通过（漏报）
- (根因) _修复_：改为显式判定：桶未启用默认加密（content.kms 无 ApplyServerSideEncryptionByDefault）→ 未通过
- (根因) 桶没有访问策略（content.policy 为空/缺失）→ 未通过
- (根因) _验证_：新增 Test_CSPMPROD3714_AwsCloudTrailBucket_RegoVerify（加密 + 策略 → 通过
- (根因) _生效_：rego 随 cspm.bundle.tar.gz 重新打包
- (修复) 并推送（a977575c9，release/3.2.0）_ _根因_：aws/trail.rego 的 cloud_not_use_s3 用 s3.content.kms.Rules[i].BucketKeyEnabled == false 和 s3.content.policy == null 判断，而这两个字段在「桶未配置加密」「桶没有访问策略」时是缺失的 —— Rego 里字段缺失使表达式未定义，规则不命中，于是这类日志桶被判为通过（漏报）
- (修复) _修复_：改为显式判定：桶未启用默认加密（content.kms 无 ApplyServerSideEncryptionByDefault）→ 未通过
- (修复) 桶没有访问策略（content.policy 为空/缺失）→ 未通过

**冲突类型**：________   **一句话 gold**：________

### B-032｜AWS｜other

**问题**：aws云 alb和vpc之间存在连线，alb和网络之间存在连线

**声明**：
- (根因) 分析 h3. 现象 AWS 云主机资产拓扑图（VPC 级别拓扑）中，ALB 与 VPC 之间、ALB 与子网（VSwitch）之间存在多余连线
- (根因) h3. 根因 前端"拓扑视角"页面调用的是 _V1 拓扑接口_ /v1/assets/topology/\{id\}/region-graph（点击 VPC 节点后进入 VPC 图，调用 /v1/assets/topology/\{id\}/vpc-graph），对应后端 service_topology.go 的 GetVpcGraph 方法
- (根因) 之前针对 ALB 连线的修复（CSPMPROD-3179/3175 等）都加在 _V2_ 拓扑（topology_v2.go 的 applyFullGraphPostProcessing），但前端实际使用的是 _V1_，V1 中没有对应的边过滤逻辑
- (根因) 具体： * *ALB→子网（VSwitch）连线*：V1 Cypher（service_topology.go:612）通过 OPTIONAL MATCH (x:CloudVswitch AND (t:CloudNatGateway OR t:CloudLoadBalancer)) 创建 VSwitch→LB 边，ResponseAfterHook（line 689-696）只过滤了涉及 VP
- (修复) （CSPMPROD-3179/3175 等）都加在 _V2_ 拓扑（topology_v2.go 的 applyFullGraphPostProcessing），但前端实际使用的是 _V1_，V1 中没有对应的边过滤逻辑
- (修复) 具体： * *ALB→子网（VSwitch）连线*：V1 Cypher（service_topology.go:612）通过 OPTIONAL MATCH (x:CloudVswitch AND (t:CloudNatGateway OR t:CloudLoadBalancer)) 创建 VSwitch→LB 边，ResponseAfterHook（line 689-696）只过滤了涉及 VPC 节点的边，*未过滤 ELB→Subnet 边*
- (修复) 该边在 V2 中已被过滤（topology_v2.go:799-804），但 V1 缺失
- (修复) ALB→VPC 连线*：V1 Cypher（line 610）创建 VPC→LB HOSTS 边，ResponseAfterHook（line 692-695）已过滤涉及 VPC 节点的边

**冲突类型**：________   **一句话 gold**：________

### B-033｜AWS｜实现有误

**问题**：AWS云“AWS 应为拥有控制台密码的所有 IAM 用户启用 MFA”实现有误。

**声明**：
- (根因) 现象：AWS 账号 [ACCOUNT_ID] 共 6 个 IAM 用户，其中 5 个拥有控制台登录密码且均未绑定 MFA，检查项「AWS 应为拥有控制台密码的所有 IAM 用户启用 MFA」扫描后仍全部显示通过
- (根因) 根因：规则 iam_console_user_not_mfa（configs/rego/ciem_rules/aws/iam.rego）用 not user.login_profile.mfa_serial_number 判断「未绑定 MFA」
- (根因) provider 对未绑定 MFA 的用户输出空字符串，而 Rego 中空串不是 false，not "" 恒为 false，规则永不命中，全部用户被兜底成「通过」
- (根因) h3. 修复 * 改为显式判空：not aws_iam_user_has_mfa(profile)，即 mfa_serial_number != "" 或 mfa_bind_required == true 视为已绑定，与阿里云、火山云同类规则口径一致
- (根因) h3. 验证 * 用工单附件 aws_input.json 的真实采集数据求值：修复前命中 0 条
- (根因) 修复后命中 5 条未通过（guoxian-admintest、guoxian-read、guoxian01、guoxian03、guoxian0
- (修复) 改为显式判空：not aws_iam_user_has_mfa(profile)，即 mfa_serial_number != "" 或 mfa_bind_required == true 视为已绑定，与阿里云、火山云同类规则口径一致
- (修复) h3. 验证 * 用工单附件 aws_input.json 的真实采集数据求值：修复前命中 0 条

**冲突类型**：________   **一句话 gold**：________

### B-034｜AWS｜other

**问题**：对接管理 aws策略文件中 有部分配置报错

**声明**：
- (修复) 修复提交 ab800a8cc 已合并到 3.1.2 和 3.1.1 主线分支并推送

**冲突类型**：________   **一句话 gold**：________

### B-035｜AWS｜实现有误

**问题**：AWS云“AWS在根帐户上启用访问密钥”检查项实现有误。

**声明**：
- (根因) provider 采集账号概览时，用 GetCallerIdentity 返回的 UserId（接入账号的 IAM 用户 ID，形如 AIDA3UXSKSTCKB5CAWDN）作为 account 资源名称
- (根因) 根账号类检查项（AWS在根帐户上启用访问密钥、AWS 根账户已配置虚拟 MFA）的风险详情因此把云资源显示成一个 IAM 用户 ID，与检查项语义不符
- (根因) 解决方案* 新增 newAccountSummaryItem()：Name 改取账号 ID（Account，形如 [ACCOUNT_ID]）
- (根因) 资源 ID（主键「主账号:[账号ID]」）保持不变，避免已有环境 cloud_resources 资源重建、历史检查项结果失去归属
- (根因) 英文环境前缀仍由平台 localizeRootAccountName 本地化
- (根因) 验证（新版 provider 采集的 aws_input_data.json，账号 [ACCOUNT_ID]）：account 资源已变为 {"id":"主账号:[ACCOUNT_ID]","name":"[ACCOUNT_ID]"}，account_access_key_enabled 命中该资源
- (根因) AccountAccessKeysPresent=1 判定未通过正确
- (根因) 修改文件* * cspm-provider: internal/pkg/cloudsdk/aws/iam

**冲突类型**：________   **一句话 gold**：________

### B-036｜AWS｜描述信息?

**问题**：AWS云“ AWS 具有管理权限的用户拥有超过90天未使用的活动访问密钥”描述信息需优化。

**声明**：
- (根因) policy b9b7bb65 的描述是单行文本且含字面 \n 与残缺的「\ n」，开头「已删除具有管理权限的用户帐户」是英文标题 Identifies user accounts with administrative permissions 的误译，页面展示可读性差
- (根因) 解决方案* 改为正常分段中文描述：识别具有管理权限、且存在活动访问密钥至少 90 天未使用的 IAM 用户，并说明密钥泄露后的风险
- (根因) 修改文件* * configs/benchmarks/cspm.rules.yaml
- (修复) 说明（修复版本 CSPM-3.2.0-U5）* *出错原因* policy b9b7bb65 的描述是单行文本且含字面 \n 与残缺的「\ n」，开头「已删除具有管理权限的用户帐户」是英文标题 Identifies user accounts with administrative permissions 的误译，页面展示可读性差
- (修复) 解决方案* 改为正常分段中文描述：识别具有管理权限、且存在活动访问密钥至少 90 天未使用的 IAM 用户，并说明密钥泄露后的风险
- (修复) 修改文件* * configs/benchmarks/cspm.rules.yaml

**冲突类型**：________   **一句话 gold**：________

### B-037｜AWS｜描述信息?

**问题**：AWS云“AWS 第三方服务账户通过 Lambda 编辑功能传递权限”检查项描述信息需优化。

**声明**：
- (根因) 检查项 e102d760（规则 lambda_edit_by_thrid_party）的中英文描述写「第三方供应商获得 lambda:AddPermission 与 iam:PassRole 权限」，而规则实际判定的是：角色信任策略允许 AWS 服务主体（ec2.amazonaws.com / lambda.amazonaws.com）代入，且该角色挂载的策略同时具备这两个动作
- (根因) 描述与实现不一致，阅读时容易误解检查对象
- (根因) 解决方案* 按实现重写中英文描述：说明 lambda:AddPermission 可以为 Lambda 函数添加基于资源的策略、把调用/管理权限授予其他 AWS 服务/账户/组织，iam:PassRole 可以把更高权限角色传递给这些服务，两者叠加后任何能使用该角色运行代码的一方（含借助该角色部署的第三方服务账户）都能把权限交给第三方实体，实现横向移动
- (根因) 修复建议补充「收紧角色信任策略只保留必要服务主体」与「为 iam:PassRole 增加 iam:PassedToService 条件并把资源限定到具体角色」
- (根因) 另外修掉本次编辑引入的重复 remediation 键（Go 的 yaml.v3 会因重复键直接解析失败，已被 Test_RuleServiceBinding_FixedRules 覆盖验证）
- (根因) 修改文件* * configs/benchmarks/
- (修复) 说明（修复版本 CSPM-3.2.0-U5）* *出错原因* 检查项 e102d760（规则 lambda_edit_by_thrid_party）的中英文描述写「第三方供应商获得 lambda:AddPermission 与 iam:PassRole 权限」，而规则实际判定的是：角色信任策略允许 AWS 服务主体（ec2.amazonaws.com / lambda.amazonaws.com）代入，且该角色挂载的策略同时具备这两个动作
- (修复) 描述与实现不一致，阅读时容易误解检查对象

**冲突类型**：________   **一句话 gold**：________

### B-038｜AWS｜描述信息?

**问题**：AWS云“AWS IAM 策略不应允许完全的 “*” 管理权限”描述信息需优化。

**声明**：
- (根因) policy 593 的中文描述存在机器翻译残渣：「您会将资源暴给可能有害的操作」（缺字）、「…"Action": "_"结束了"Resource": "_"」（误译结尾词），阅读体验差且语义不清
- (根因) 解决方案* 重写描述与修复建议：按最小权限原则表述风险，明确「应删除或收紧包含 Effect=Allow、Action=_、Resource=_ 声明的策略」，并给出控制台操作路径
- (根因) 修改文件* * configs/benchmarks/cspm.rules.yaml
- (修复) 说明（修复版本 CSPM-3.2.0-U5）* *出错原因* policy 593 的中文描述存在机器翻译残渣：「您会将资源暴给可能有害的操作」（缺字）、「…"Action": "_"结束了"Resource": "_"」（误译结尾词），阅读体验差且语义不清
- (修复) 解决方案* 重写描述与修复建议：按最小权限原则表述风险，明确「应删除或收紧包含 Effect=Allow、Action=_、Resource=_ 声明的策略」，并给出控制台操作路径
- (修复) 修改文件* * configs/benchmarks/cspm.rules.yaml

**冲突类型**：________   **一句话 gold**：________

### B-039｜AWS｜other

**问题**：aws 负载均衡alb到主机之间没有连线

**声明**：
- (根因) 分析 h3. 问题现象 AWS ALB 与后端 VM（ECS）之间在主机资产拓扑图中没有连线
- (根因) h3. 根因 commit acf1473ca（CSPMPROD-3011 修复）在重构 buildCloudLoadBalancerRelations 时，意外回退了 CSPMPROD-3176/3178 的修复——将已提取的独立方法 buildCloudLoadBalancerRelationSets 改回了内联闭包，_丢失了 LB→Instance 和 LB→ENI 的 CONNECTED_TO 边创建逻辑_
- (修复) ）在重构 buildCloudLoadBalancerRelations 时，意外回退了 CSPMPROD-3176/3178 的修复——将已提取的独立方法 buildCloudLoadBalancerRelationSets 改回了内联闭包，_丢失了 LB→Instance 和 LB→ENI 的 CONNECTED_TO 边创建逻辑_

**冲突类型**：________   **一句话 gold**：________

### B-040｜AWS｜描述信息?

**问题**：AWS云“ AWS IAM 策略允许用户通过 `PassRole` 及 Glue 开发终端节点权限进行权限提升”描述信息需优化。

**声明**：
- (根因) policy f0b8cc40 的描述写的是 glue:CreateDevEndpoint（创建开发端点），而规则 iam_user_policy_pe_glue_develop_endpoint 实际判定 iam:PassRole + glue:GetDevEndpoint / glue:UpdateDevEndpoint，描述描述的风险路径与实际检查不一致
- (根因) 解决方案* 描述改为与实现一致：拥有 iam:PassRole 与 Glue 开发终端节点读取/修改权限时，可修改已有开发终端节点的配置并配合 PassRole 替换其执行角色，从而以更高权限角色身份运行代码实现提权
- (根因) 修改文件* * configs/benchmarks/cspm.rules.yaml 与最新的里数据不符合cspm.rules.yaml !screenshot-1.png|thumbnail! h3. 问题定位 * 现象：检查项描述写的是 glue:GetDevEndpoint / glue:UpdateDevEndpoint，与规则 rql 不一致
- (根因) rql 实际校验 CONTAINS ALL('iam:PassRole','glue:CreateDevEndpoint','glue:GetDevEndpoint')，描述里既漏了 Create，又多出 Up
- (修复) 说明（修复版本 CSPM-3.2.0-U5）* *出错原因* policy f0b8cc40 的描述写的是 glue:CreateDevEndpoint（创建开发端点），而规则 iam_user_policy_pe_glue_develop_endpoint 实际判定 iam:PassRole + glue:GetDevEndpoint / glue:UpdateDevEndpoint，描述描述的风险路径与实际检查不一致
- (修复) 解决方案* 描述改为与实现一致：拥有 iam:PassRole 与 Glue 开发终端节点读取/修改权限时，可修改已有开发终端节点的配置并配合 PassRole 替换其执行角色，从而以更高权限角色身份运行代码实现提权
- (修复) 修改文件* * configs/benchmarks/cspm.rules.yaml 与最新的里数据不符合cspm.rules.yaml !screenshot-1.png|thumbnail! h3. 问题定位 * 现象：检查项描述写的是 glue:GetDevEndpoint / glue:UpdateDevEndpoint，与规则 rql 不一致
- (修复) rql 实际校验 CONTAINS ALL('iam:PassRole','glue:CreateDevEndpoint','glue:GetDevEndp

**冲突类型**：________   **一句话 gold**：________

### B-041｜AWS｜检查结果

**问题**：AWS云新增安全组相关检查项未实现。

**声明**：
- (修复) 提交：7b48c932c（release/3.2.0，已推送远程） *问题原因*：AWS 安全组「允许互联网流量到 SSH(22)/RDP(3389) 端口」两条检查项的实现放在 cspm_rules.aws.security_group 包、元数据 service 也写成 security_group，而安全组数据由 ec2 路由（ec2.DescribeSecurityGroups）产出、数据键是 security_groups
- (修复) 平台按 service 拉取路由时不会拉取安全组，按 data.cspm_rules.aws.<service>.<rule> 求值也解析不到规则，检查项在界面上永远没有扫描结果
- (修复) 修复内容*： * 规则实现移入 configs/rego/cspm_rules/aws/ec2.rego（package cspm_rules.aws.ec2），判定口径保持与 rql 一致：ipPermissions 中存在（IpRanges 含 [IP]/0 或 Ipv6Ranges 含 ::/0）且端口区间覆盖目标端口的 tcp 入站规则即命中
- (修复) 检查项元数据 service: security_group → ec2，删除已无引用的 {

**冲突类型**：________   **一句话 gold**：________

### B-042｜AWS｜other

**问题**：aws redis数据库没有同步

**声明**：
- (根因) AWS ElastiCache Redis 走的是 raw 资源拉取链路，数据存入 cloud_resources 表，但 Neo4j 拓扑只从 cloud_db_instances 表导入数据库节点，导致 ElastiCache Redis 不出现在拓扑图中
- (修复) 内容 h4. 根因 AWS ElastiCache Redis 走的是 raw 资源拉取链路，数据存入 cloud_resources 表，但 Neo4j 拓扑只从 cloud_db_instances 表导入数据库节点，导致 ElastiCache Redis 不出现在拓扑图中

**冲突类型**：________   **一句话 gold**：________

### B-043｜AWS｜实现有误

**问题**：AWS云“ AWS安全组允许RDP端口上的所有流量（3389）”实现有误。

**声明**：
- (根因) 与 SSH(22) 同一处实现——IpProtocol="-1"（控制台「所有流量」）没有 FromPort/ToPort，原实现要求 IpProtocol == "tcp" 并比较端口区间，导致漏判
- (根因) 修复：按 AWS 语义把 -1 及非 tcp/udp/icmp/icmpv6 的协议号视为任意端口，并兼容 content/content.raw 两种采集形态
- (根因) 提交：cspm d052f1066，新增回归用例 Test_AwsSecurityGroupSshRdp_RegoVerify
- (根因) > 上线需重新生成并导入加密规则包（make rule-cspm：基线/规则/高危 API 一起刷新）
- (修复) ：AWS 安全组允许 RDP 端口上的所有流量（3389）（实现有误） * 根因：与 SSH(22) 同一处实现——IpProtocol="-1"（控制台「所有流量」）没有 FromPort/ToPort，原实现要求 IpProtocol == "tcp" 并比较端口区间，导致漏判
- (修复) 修复：按 AWS 语义把 -1 及非 tcp/udp/icmp/icmpv6 的协议号视为任意端口，并兼容 content/content.raw 两种采集形态
- (修复) 提交：cspm d052f1066，新增回归用例 Test_AwsSecurityGroupSshRdp_RegoVerify
- (修复) > 上线需重新生成并导入加密规则包（make rule-cspm：基线/规则/高危 API 一起刷新）

**冲突类型**：________   **一句话 gold**：________

### B-044｜AWS｜实现有误

**问题**：AWS云“AWS 应删除90天未使用的 IAM 用户证书”实现有误。

**声明**：
- (根因) 规则 iam_unused_ak_not_delete 按 ali/tencent 的采集格式编写（读 user.access_key 与 user.created_at.seconds），而 AWS 云身份权限扫描的输入是 dto.IamUser（字段为 access_keys + RFC3339 字符串），两处都取不到值，规则恒不命中、检查项永远「通过」
- (根因) 另外原实现用「用户创建时间」判断从未使用过的密钥，会把刚创建但还没用过的密钥直接误判为风险
- (根因) 解决方案* 改用 aws_user_access_keys()（access_keys，兼容 iam proto 的 access_key）与 aws_timestamp_days_ago()（同时支持 RFC3339 字符串与 {"seconds":N}），只统计启用状态（status=Active）的密钥
- (根因) 使用过的按 last_used_date 计算闲置天数，从未使用的按密钥创建时间计算
- (根因) 验证（aws_input_data.json，2026-10-20）：guoxian01 两把 Active 密钥 2026-03-25 创建、从未使用（208 天）→ 未通过
- (根因) guoxian-read 当天使用过 → 通过
- (根因) guoxian-admintest 密钥仅 3 天 → 通过（旧实现会误判）
- (根因) 修复前同一份数据无任何命中

**冲突类型**：________   **一句话 gold**：________

### B-045｜AWS｜实现有误

**问题**：AWS云“AWS S3 存储桶使用策略过度宽松的客户管理密钥（CMK）进行加密“检查项实现有误。

**声明**：
- (根因) 桶与 KMS 密钥的关联此前用全等（kmsMasterKeyID == keyArn），rql 用的是 contains
- (根因) 加密算法用全等匹配固定列表
- (根因) 当密钥 ID/ARN 形态与采集值不完全一致时关联失败，检查项恒为通过（漏报）
- (根因) h3. 生效方式 rego 打包在 cspm.bundle.tar.gz（make bundle 上传 3.2.0/，运行时下载到 /opt/cspm/configs/rules/），需随发布重新打包后生效
- (根因) 不涉及 provider proto 契约，无需打 tag
- (根因) h3. 验证 新增回归用例 platform/app/services/service_aws_s3_reporter_3547_3554_rego_verify_test.go（按 rql 口径构造桶/接入点数据逐条断言），并复跑工单附件真实数据用例
- (修复) 并提交：570325c7f（release/3.2.0）* h3. 修复 按 判定口径按 configs/benchmarks/cspm.rules.yaml 中该检查项的 rql 对齐
- (修复) 对齐 KMS 关联口径：sseAlgorithm 改为 contains aws:kms（覆盖 aws:kms / aws:kms:dsse）、kmsMasterKeyID 必须存在、桶与密钥按「kmsMasterKeyID contains keyArn」关联、密钥需 keyManager=CUSTOMER 且 keyState=Enabled、密钥策略需存在任意主体且无 Condition 的语句

**冲突类型**：________   **一句话 gold**：________

### B-046｜AWS｜修复建议

**问题**：AWS云“确保S3存储桶启用了MFA Delete”检查项修复建议需优化。

**声明**：
- (根因) 现象：修复建议让用户在 AWS 管理控制台「Properties → Versioning → 启用 MFA Delete」，但控制台并没有这个开关，IAM 用户/角色也无法开启，按建议无法完成整改
- (根因) 根因：文案沿用控制台操作路径，与 AWS 实际能力不符——MFA Delete 只能用账号根用户凭证加 MFA 动态码，通过 API/CLI 开启
- (根因) h3. 验证 * 规则库导入后接口 /v1/policy/benchmark/rule/2603 返回新的修复建议（含根账号
- (修复) 建议让用户在 AWS 管理控制台「Properties → Versioning → 启用 MFA Delete」，但控制台并没有这个开关，IAM 用户/角色也无法开启，按建议无法完成整改
- (修复) 根因：文案沿用控制台操作路径，与 AWS 实际能力不符——MFA Delete 只能用账号根用户凭证加 MFA 动态码，通过 API/CLI 开启
- (修复) h3. 验证 * 规则库导入后接口 /v1/policy/benchmark/rule/2603 返回新的修复建议（含根账号说明、执行命令

**冲突类型**：________   **一句话 gold**：________

### B-047｜AWS｜实现有误

**问题**：AWS云“AWS S3 存储桶策略未强制要求仅使用 HTTPS 请求"检查项实现有误。

**声明**：
- (根因) 实现与 rql 的判定点一致（缺少强制 HTTPS 的 Deny 语句即未通过）
- (根因) 工单截图中的桶策略是 Effect=Allow + Condition.Bool.aws:SecureTransport=false，语义上是「允许非 HTTPS 请求」，并非强制 HTTPS，因此未通过为预期结果
- (根因) h3. 生效方式 rego 打包在 cspm.bundle.tar.gz（make bundle 上传 3.2.0/，运行时下载到 /opt/cspm/configs/rules/），需随发布重新打包后生效
- (根因) 不涉及 provider proto 契约，无需打 tag
- (根因) h3. 验证 新增回归用例 platform/app/services/service_aws_s3_reporter_3547_3554_rego_verify_test.go（按 rql 口径构造桶/接入点数据逐条断言），并复跑工单附件真实数据用例
- (修复) 并提交：570325c7f（release/3.2.0）* h3. 修复 按 判定口径按 configs/benchmarks/cspm.rules.yaml 中该检查项的 rql 对齐
- (修复) 复核并固化口径：只有「Deny + Action=s3:* + 任意主体 + Condition.Bool.aws:SecureTransport=false」的语句才算强制 HTTPS
- (修复) 仅有 Allow 语句带 SecureTransport=false 不算强制（该语句反而允许非 HTTPS 访问），判未通过

**冲突类型**：________   **一句话 gold**：________

### B-048｜阿里云｜other

**问题**：容器资产详情，数据同步有问题

**声明**：
- (修复) ✅ h3. 根本原因 发现两个问题： _1. GetClusterGraph 缺少边匹配_ service_topology.go:683-686 的 OPTIONAL MATCH 只匹配了 LoadBalancer→Internet 和 Namespace→Cluster 的边，缺少 LoadBalancer→Namespace 的边匹配，导致拓扑图中无法显示 LoadBalancer 与 Namespace 的连线
- (修复) _2. GetClusterHierarchGraph cluster_id 硬编码_ service_topology.go:813 中 child.cluster_id = 1 硬编码为 1，应该使用参数 cluster_id，导致只有 cluster_id 为 1 的集群才能正确查询到 Pod/Service
- (修复) h3. 修复方案 _1. GetClusterGraph 添加 LoadBalancer→Namespace 边匹配_ {code:diff} OPTIONAL MATCH p = (t)-[]-(x) WHERE (t:CloudLoadBalancer AND x:Internet) OR * (t:CloudLoadBalancer AND x:KubeNamespace AND x.cluster_id = $

**冲突类型**：________   **一句话 gold**：________

### B-049｜阿里云｜检查结果

**问题**：阿里云人工智能配置风险-检查项  用户的模型在线服务EAS存在过度授权 检查结果有问题

**声明**：
- (根因) 服务键与日志 event_source 不一致
- (根因) EAS 控制台调用在日志里的 eventSource 是 pai-eas.cn-hangzhou.aliyuncs.com，而 yaml/rego 用的是 eas，两处都取不到，「近 30 天是否调用过」恒为未调用，误报
- (根因) 修复：服务键统一为 pai-eas（取值仍保留 eas: 前缀供策略匹配）
- (根因) 采集侧高危日志过滤同时接受 yaml service 键
- (根因) 提交：cspm f1df8bcbc，新增回归用例 Test_AliAispmOverAuthorized_RegoVerify
- (根因) > 上线需重新生成并导入加密规则包（make rule-cspm：基线/规则/高危 API 一起刷新）
- (根因) 补充修复（依据实际日志 actiontrail_events.json）* 附件日志显示该服务在 actiontrail 里出现的服务名形态与预期不同： || 事件 || eventSource || | CreateService / DeleteService | pai-eas-share.cn-beijing.aliyuncs.com | | CreateInstance / DeleteInstance | pai-dsw-share.cn-beijing.ali
- (修复) ：用户的模型在线服务EAS存在过度授权（误报） * 根因：服务键与日志 event_source 不一致

**冲突类型**：________   **一句话 gold**：________

### B-050｜阿里云｜检查结果

**问题**：阿里云 云资源配置风险 访问策略设置检查结果有问题

**声明**：
- (根因) 检查项 352「访问策略设置」要求互联网边界入向/出向各有一条兜底拒绝策略（最低优先级 + 动作拒绝 + 协议 ANY），但 rego 只按 Proto == "ANY" 判断
- (根因) 控制台把这类兜底策略存为 *网络传输协议=TCP + 应用协议=ANY + 端口=0/0*，接口返回 Proto="TCP"、ApplicationNameList=["ANY"]、DestPort="0/0"，于是*已存在的兜底策略被判为缺失 → 误报*（截图：CSPM 显示「未通过」，而控制台入向/出向均已有 [IP]/0 → [IP]/0 丢弃策略）
- (根因) h3. 解决办法 configs/rego/cspm_rules/ali/firewall.rego 新增 any_protocol / any_application / any_port，兜底策略的「协议不限」判定改为 Proto == "ANY" *或*（应用协议不限（ApplicationName 或 ApplicationNameList 含 ANY）且端口为 0/0）
- (根因) 入向、出向、地址簿三种兜底策略判定同步
- (根因) 策略 ID 634「VPC边界策略设置」同源缺陷已一并修复
- (根因) h3. 验证 * 回归用例 Test_AliCfwDenyAllPolicy}
- (修复) h3. 验证 * 回归用例 Test_AliCfwDenyAllPolicy：修复前「控制台形态」场景命中（＝误报），修复后不命中
- (修复) 缺兜底/未启用/非最低优先级/端口受限等仍正确命中

**冲突类型**：________   **一句话 gold**：________

### B-051｜阿里云｜other

**问题**：阿里云资产拓扑详情中vpc外展示了acl

**声明**：
- (根因) 进展 h3. 问题描述 阿里云资产拓扑详情中，VPC内展示了ACL节点，且ACL在VPC分组外面
- (根因) 预期：拓扑详情中不展示ACL
- (修复) ACL 不应出现在 VPC 视图中（与 CSPMPROD-3024 ECS 不应出现在 VPC 视图同理）
- (修复) Neo4j 中 VPC-ACL 边为 PROTECTED_B

**冲突类型**：________   **一句话 gold**：________

### B-052｜阿里云｜other

**问题**：拓扑中公网clb 识别成为内部lb，位置也不对

**声明**：
- (根因) _：importer 的 buildCloudLoadBalancerRelationSets 只在 PubliclyAccessible=true \&\& len(Vips)>0 时创建 EIP→LB 边
- (根因) 但阿里云 CLB 的公网 IP 不是 EIP，Neo4j 中没有对应 EIP 节点，导致 EIP→LB 边不存在
- (根因) V2 拓扑后处理无法通过 internet→elb 边识别为外部 LB，标记为"内部LB"，位置在图底部
- (根因) _修复方案_：PubliclyAccessible=true 时添加 Internet→LB ROUTED_TO 边（与 DB 实例一致），不再依赖 EIP→LB 边
- (根因) 该边被 Cypher query3 查询，后处理标记 IsExternalLb=true，LB 显示为外部 LB 并在 Internet 和 VPC 之间
- (根因) _修改文件_： * platform/app/services/service_neo4j_resources_importer.go — 新增 Internet→LB ROUTED_TO 边 * platform/app/services/service_neo4j_lb_instance_edge_test.go — 新增 2 个测试用例 代码已合并到 release/3
- (修复) 说明 _根因_：importer 的 buildCloudLoadBalancerRelationSets 只在 PubliclyAccessible=true \&\& len(Vips)>0 时创建 EIP→LB 边
- (修复) 但阿里云 CLB 的公网 IP 不是 EIP，Neo4j 中没有对应 EIP 节点，导致 EIP→LB 边不存在

**冲突类型**：________   **一句话 gold**：________

### B-053｜阿里云｜other

**问题**：安全资产，腾讯云，阿里云上 防火墙和waf已经删除，cspm没有同步删除

**声明**：
- (根因) 腾讯云账号未开通 CFW（或实例已删）时，DescribeCfwInsStatus/DescribeSwitchLists 返回「未开通/未购买/资源不存在」类业务错误
- (根因) provider 原样上抛、platform 防误删吞错（return nil），清理比对（OnDeletedIDs）永不执行 → 云端已删实例在平台永不清理（含 CSPMPROD-3480 修复前按地域重复落库的历史行）
- (根因) 注：腾讯 WAF「未开通」实测已返回空列表（无此问题）
- (根因) 阿里 WAF/CFW 同样验证返回空或已由既有链路覆盖
- (根因) 待 provider 镜像滚动后，报告人环境残留实
- (修复) 前按地域重复落库的历史行）
- (修复) 注：腾讯 WAF「未开通」实测已返回空列表（无此问题）
- (修复) 阿里 WAF/CFW 同样验证返回空或已由既有链路覆盖

**冲突类型**：________   **一句话 gold**：________

### B-054｜阿里云｜other

**问题**：微软云公网nat没有配置dnat 但是也关联了主机

**声明**：
- (根因) 分析 Azure NAT 网关不使用 DNAT 规则（与华为云/阿里云不同），当 internalIPs 为空时，代码 fallback 到 VSwitch 维度统计实例数，导致 NAT 网关错误关联了整个子网内的所有实例
- (根因) h3. 修复方案 移除 service_cloud_nat.go 中两处 VSwitch fallback 逻辑（DecorateItem 和 buildNatDTO），只保留 DNAT internalIP 计数逻辑
- (根因) 无 DNAT 规则时关联主机数为 0
- (根因) {code} platform/app/services/service_cloud_nat.go: * 2处 else if model.VswitchID != "" { resp.CloudInstanceNum = ...CountByVSwitchIDAndAccountID(...) } 已删除 {code} h3. CI/部署状态 * CI: ✅ green (pipeline 3176383) * QA 镜像: ✅ 已更新 (floating tag 3.1.1)
- (修复) 已提交 _分支:_ release/3.1.1 (commit bbc492b31) _Cherry-pick:_ release/3.2.0 h3. 根因分析 Azure NAT 网关不使用 DNAT 规则（与华为云/阿里云不同），当 internalIPs 为空时，代码 fallback 到 VSwitch 维度统计实例数，导致 NAT 网关错误关联了整个子网内的所有实例
- (修复) h3. 修复方案 移除 service_cloud_nat.go 中两处 VSwitch fallback 逻辑（DecorateItem 和 buildNatDTO），只保留 DNAT internalIP 计数逻辑
- (修复) 无 DNAT 规则时关联主机数为 0
- (修复) {code} platform/app/services/service_cloud_nat.go: * 2处 else if model.VswitchID != "" { resp.CloudInstanceNum = ...CountByVSwitchIDAndAccountID(...) } 已删除 {code} h3. CI/部署状态 * CI: ✅ green (pipeline 3176383) * QA 镜像: ✅ 已更新 (floating tag 3.1.1)

**冲突类型**：________   **一句话 gold**：________

### B-055｜阿里云｜other

**问题**：阿里云windows主机扫描主机风险后，修改主机上webshell文件，再次扫描的风险中存在已经删除的webshell

**声明**：
- (根因) 当 webshell/virus 文件被删除后再次扫描，扫描结果为空时跳过 diff 逻辑，导致已不存在的风险仍显示在风险列表中
- (修复) 方案 *提交*: 706d7dfff (2026-04-01) h3. 问题根因 当 webshell/virus 文件被删除后再次扫描，扫描结果为空时跳过 diff 逻辑，导致已不存在的风险仍显示在风险列表中

**冲突类型**：________   **一句话 gold**：________

### B-056｜阿里云｜检查结果

**问题**：阿里云云资源配置 VPC防火墙云企业网（企业版）IPS白名单检查结果有问题

**声明**：
- (根因) 检查项 845「VPC防火墙云企业网（企业版）IPS白名单」漏报：provider 采集的 content.vpc_firewall_ips_whitelist 结构为 [{vpc_firewall_id, whitelist:{Whitelists:[{ListValue, WhiteListValue, ...}]]，而 rego 按对象直接取 ...vpc_firewall_ips_whitelist.Whitelists[_].ListValue，取不到任何白名单项，白名单中的 [IP]/0 因此漏报
- (根因) h3. 解决办法 本单与 CSPMPROD-3496（高速通道 IPS 白名单，策略ID 844）同源，已随 37a2a0dc6 一并修复：取值路径修正为 [_].whitelist.Whitelists[_]，并新增 catchall_whitelist 同时覆盖 ListValue（逗号分隔地址串）与 WhiteListValue（地址数组）
- (根因) h3. 验证 回归用例 Test_AliCfwCenIpsWhitelist（含 cfw_vpc_cen_enterprise_ips_whitelist_catchall）覆盖：白名单含 [IP]/0（命中）、仅具体地址、White
- (修复) 取值路径修正为 [_].whitelist.Whitelists[_]，并新增 catchall_whitelist 同时覆盖 ListValue（逗号分隔地址串）与 WhiteListValue（地址数组）
- (修复) h3. 验证 回归用例 Test_AliCfwCenIpsWhitelist（含 cfw_vpc_cen_enterprise_ips_whitelist_catchall）覆盖：白名单含 [IP]/0（命中）、仅具体地址、Whitelists 为空、未采集到数据
- (修复) h3. 变更 * cspm release/3.2.0 @ 37a2a0dc6（configs/rego 随 platform 配置发布） 还有问题，配置和之前一样 h3. 问题定位

**冲突类型**：________   **一句话 gold**：________

### B-057｜阿里云｜other

**问题**：阿里云 安全资产 云防火墙  vpc边界防火墙没有同步删除

**声明**：
- (根因) 现象：阿里云云防火墙已退订（云端 VPC 边界资产为空），平台仍显示 vpc1--vpc-host * 根因：阿里云 CFW 为账号级全局订阅（调度 region="global"），但实例落库 region 是云侧真实地域（如 cn-hangzhou）
- (根因) 清理比对 GetCfwIDsByAccountIDAndRegion(account,"global") 永远查不到存量行，云端删光后删除比对无差异可删 h3. 修复 * platform service_cloud_cfw.go：global 调度时同步前存量 ID 改按账号全量取（每次同步本就是账号级全量，无跨地域误删风险
- (根因) 空枚举门禁仍生效） h3. 验证 * go build + 单测通过
- (根因) commit 265bc5aa3（cspm release/3.2.0）
- (根因) 待测试环境滚动后触发同步回归（需连续两轮同步触发空枚举确认门禁后清理）
- (修复) platform service_cloud_cfw.go：global 调度时同步前存量 ID 改按账号全量取（每次同步本就是账号级全量，无跨地域误删风险
- (修复) 空枚举门禁仍生效） h3. 验证 * go build + 单测通过
- (修复) commit 265bc5aa3（cspm release/3.2.0）

**冲突类型**：________   **一句话 gold**：________

### B-058｜阿里云｜修复建议

**问题**：阿里云 云资源配置风险 检查项 回源配置（3.0版本）的修复建议需要细化

**声明**：
- (根因) 现象：检查项「回源配置（3.0版本）」详情的修复建议只有一句「在ECS安全组或SLB、ALB白名单内添加WAF回源IP条目，参见帮助资源」，现场无法据此定位操作入口
- (根因) 根因：configs/benchmarks/cspm.rules.yaml 中 policy_id 636 的 remediation / remediation_en 未细化
- (根因) h3. 修复 细化为 6 步可执行指引（中英文同步）： h1. WAF3.0 控制台「接入管理 > CNAME接入」获取回源服务器地址与 WAF 回源 IP 段（IPv4+IPv6）
- (根因) h1. 回源为 ECS：安全组「配置规则 > 入方向 > 手动添加」，协议 TCP、端口 80/80 与 443/443，IPv4 段填授权对象、IPv6 段填 IPv6 源地址，逐条添加全部回源段
- (根因) h1. 回源为 CLB/ALB：监听「访问控制 > 白名单」，新建策略组加入全部回源段并绑定业务监听
- (根因) h1. 校验未放通 [IP]/0
- (根因) h3. 验证 * 规则 YAML 解析通过（1585 条检查项，数量不变）
- (根因) 新增测试 Test_AliWafBackToOrigin3RemediationDetailed 通过，锁定中英文分步指引与 ECS/负载均衡两条路径

**冲突类型**：________   **一句话 gold**：________

### B-059｜阿里云｜other

**问题**：安全资产 腾讯云阿里云上防火墙和waf已经释放，cspm上资产没有同步删除

**声明**：
- (根因) （云防火墙 / 云 WAF 同步只做 upsert、无清理），由同一提交 1d0c2cc6a 一并修复，已在 release/3.2.0
- (修复) ，与 CSPMPROD-3473 同根因（云防火墙 / 云 WAF 同步只做 upsert、无清理），由同一提交 1d0c2cc6a 一并修复，已在 release/3.2.0

**冲突类型**：________   **一句话 gold**：________

### B-060｜阿里云｜检查结果

**问题**：阿里云，云防火墙资产，vpc边界防火墙-基础版已经不支持创建，配置风险中不再展示基础版的检查项

**声明**：
- (根因) 阿里云已不再支持创建「VPC 边界防火墙-云企业网（基础版）」实例，账号里不可能再有该类实例，841（开启VPC防火墙云企业网（基础版）IPS开关）与 843（VPC防火墙云企业网（基础版）IPS白名单）只会恒判「通过」并留在配置风险/资源详情的检查项列表里，属无效噪声
- (根因) 解决方案* 从 configs/benchmarks/cspm.rules.yaml 删除 policy_id 841 与 843 两条检查项
- (根因) 规则导入（ImportBenchmarRules）会按 rule_type 删除不在导入数据里的规则及其 benchmark_rule_maps 关联
- (根因) 按需求本次不处理存量环境已落库的检查项结果
- (根因) rego 规则函数保留并在注释中标注【已下线】及原因，便于云厂商恢复基础版时加回 yaml 条目
- (根因) 阿里云云防火墙检查项由 20 条变为 18 条
- (根因) 修改文件* * configs/benchmarks/cspm.rules.yaml * configs/rego/cspm_rules/ali/firewall.rego
- (修复) 说明（修复版本 CSPM-3.2.0-U5）* *出错原因* 阿里云已不再支持创建「VPC 边界防火墙-云企业网（基础版）」实例，账号里不可能再有该类实例，841（开启VPC防火墙云企业网（基础版）IPS开关）与 843（VPC防火墙云企业网（基础版）IPS白名单）只会恒判「通过」并留在配置风险/资源详情的检查项列表里，属无效噪声

**冲突类型**：________   **一句话 gold**：________

### B-061｜阿里云｜检查结果

**问题**：阿里云人工智能配置风险-检查项 用户的大模型服务平台百炼存在过度授权 检查结果有问题

**声明**：
- (根因) cloud_apis.service（cspm.high-risk-api.yaml）与日志里的 event_source 对不上——yaml 用的是 RAM action 命名空间 sfm，而日志 eventSource 产品码与之不一致，导致规则里 lower(trail.actionInfo[i].service) == "sfm" 与 additional.api.sfm 取不到，「近 30 天是否调用过高危 API」恒为「未调用」，真正在用的用户被误报成过度授权
- (根因) 修复：服务键按现网日志统一为 sfm（取值仍保留 sfm: 前缀供策略侧匹配）
- (根因) 采集侧 service_simple_consumer 的高危日志过滤不再只认值前缀，同时接受 yaml 的 service 键，避免这类服务的调用日志被整体丢弃
- (根因) 提交：cspm f1df8bcbc，新增回归用例 Test_AliAispmOverAuthorized_RegoVerify、Test_AliAispmRegoServiceLiteralsExistInHighRiskApi
- (根因) > 上线需重新生成并导入加密规则包（make rule-cspm：基线/规则/高危 API 一起刷新）
- (修复) ：用户的大模型服务平台百炼存在过度授权（误报） * 根因：cloud_apis.service（cspm.high-risk-api.yaml）与日志里的 event_source 对不上——yaml 用的是 RAM action 命名空间 sfm，而日志 eventSource 产品码与之不一致，导致规则里 lower(trail.actionInfo[i].service) == "sfm" 与 additional.api.sfm 取不到，「近 30 天是否调用过高危 API」恒为「未调用」，真正在用的用户被误报成过度授权
- (修复) 修复：服务键按现网日志统一为 sfm（取值仍保留 sfm: 前缀供策略侧匹配）
- (修复) 采集侧 service_simple_consumer 的高危日志过滤不再只认值前缀，同时接受 yaml 的 service 键，避免这类服务的调用日志被整体丢弃

**冲突类型**：________   **一句话 gold**：________

### B-062｜阿里云｜检查结果

**问题**：阿里云人工智能配置风险-检查项 角色相关多个检查项 检查结果有问题

**声明**：
- (根因) （同一类问题）：检查项的服务键与日志里的 event_source 对不上，导致「近 30 天是否调用过高危 API」恒为未调用，在用资源被误报
- (根因) 检查项视角里只有 灵骏/图像搜索 正常（它们的服务键恰好一致），自然语言处理/百炼/EAS/PAI 全部误报，角色态检查项则漏报
- (根因) 修复：按现网日志统一服务键——百炼 sfm、自然语言处理 alinlp-share、EAS pai-eas、灵骏 eflo-controller-share、图像搜索 imagesearch-share
- (根因) PAI 子服务按网关归并：pai-eas / pai-dsw-share / pai-dlc-share，工作空间、模型、镜像、数据集、代码源、推荐服务统一走 aiworkspace-share
- (根因) 取值仍保留 RAM action 前缀，策略侧匹配不变
- (根因) 同时修采集侧 service_simple_consumer：日志过滤原先只认值前缀，会把这些服务的高危调用日志整体丢弃
- (根因) 提交：cspm f1df8bcbc，新增回归用例覆盖用户态与角色态
- (根因) > 上线需重新生成并导入加密规则包（make rule-cspm：基线/规则/高危 API 一起刷新）

**冲突类型**：________   **一句话 gold**：________

### B-063｜阿里云｜检查结果

**问题**：阿里云 云身份配置风险   确保不存在root帐户访问密钥 检查结果有问题

**声明**：
- (根因) ListAccessKeys 不指定 UserName 时返回的是「当前调用者」的 AccessKey
- (根因) 平台用 RAM 用户凭据接入时，拿到的是该 RAM 用户的密钥，却被记成主账号（根账号）的 access_keys，导致「确保不存在root帐户访问密钥」对主账号误报未通过
- (根因) h3. 修复 provider（ddcbb93e，internal/pkg/cloudsdk/ali/ram/account_summary.go）新增 isNonRootCaller 判断（ARN 含 ":user/" 或 IdentityType=RAMUser 视为 RAM 用户）：只有调用者本身不是 RAM 用户时才把 ListAccessKeys 结果记为主账号的 access_keys，RAM 用户场景跳过并打 warning
- (根因) 已推送 release/3.2.0
- (根因) h3. 验证 provider go build ./... 通过
- (根因) 平台新增/复跑回归用例通过（3555：控制台已禁用不命中 / 仍可登录且从未登录命中 / 仍可登录但近期登录不命中，改动前「控制台已禁用」用例实测失败）
- (根因) h3. ⚠️ 发布耦合 平台 rego 与 cspm-provider 镜像需同批发布：只更新平台不更新 provider 时，阿里云「90天未登录用户被禁用控制台登录」会因拿不到 console_logi
- (修复) 平台 ce57ec6d3 + provider ddcbb93e（release/3.2.0）* h3. 根因 ListAccessKeys 不指定 UserName 时返回的是「当前调用者」的 AccessKey

**冲突类型**：________   **一句话 gold**：________

### B-064｜阿里云｜other

**问题**：阿里云删除集群资产后，资产拓扑中存在集群自动创建的交换机

**声明**：
- (根因) 第一版修复（bf3296f32）在 VPC SyncRemoval 中加入级联删除，仅覆盖_新删除_场景
- (根因) QA 环境中的 VPC 在第一版修复部署前已被删除，其下 3 个 VSwitch（id=19,20,21）成为永久孤儿残留
- (根因) VSwitch 同步依赖 VPC 存在（仅在 VPC Saver 回调中触发），VPC 删除后 VSwitch 自己的 OnDeletedIDs 永不触发
- (修复) ，代码已合并到 release/3.1.1 和 release/3.1.2
- (修复) h3. 问题原因 阿里云删除集群时，集群自动创建的 VPC 和交换机(vSwitch) 也会被云端删除
- (修复) 但 CSPM 的 VPC 删除逻辑 SyncRemoval 只删除 VPC 自身的 DB 记录，_不级联删除其下的 vSwitch_
- (修复) vSwitch 同步只在云端仍存在的 VPC 下执行（在 SyncCloudVpcs 的 Saver 回调中调用 SyncCloudSubnets），VPC 从云端删除后不再出现在 resp.Vpcs 中，其下 vSwitch 的 OnDeletedIDs diff 检测永远不触发
- (修复) 结果：vSwitch DB 记录残留 → Neo4j 拓扑节点残留（AfterDelete 钩子未触发） → 前端点击详情报错

**冲突类型**：________   **一句话 gold**：________

### B-065｜阿里云｜检查结果

**问题**：阿里云 云资源配置风险  开启互联网防护IPS开关检查结果有问题

**声明**：
- (根因) 检查项 838「开启互联网防护IPS开关」要求判断威胁引擎运行模式是否为拦截模式，但 rego 取的是 default_ips_config.BasicRules == 0 && default_ips_config.EnableAllPatch == 0
- (根因) EnableAllPatch *不属于* DescribeDefaultIPSConfig 响应（它属于修改请求参数），取值恒为 undefined，*规则不会命中（漏报）*
- (根因) 且即便命中，判定的也是基础防御/虚拟补丁开关，而非检查项要求的运行模式（截图：「威胁引擎运行模式：观察」却显示「通过」）
- (根因) h3. 解决办法 改为判定 default_ips_config.RunMode != 1（1=拦截模式、0=观察模式）
- (根因) h3. 验证 * 回归用例 Test_AliCfwIpsRunMode：RunMode=0 命中、RunMode=1 不命中、未采集到配置不误报
- (根因) 真实账号数据中 default_ips_config 仅含 BasicRules / CtiRules / MaxSdl / PatchRules / RuleClass / RunMode（确认无 EnableAllPatch），印证原实现恒不命中
- (根因) h3. 变更 * cspm release/
- (修复) 请求参数），取值恒为 undefined，*规则不会命中（漏报）*

**冲突类型**：________   **一句话 gold**：________

### B-066｜阿里云｜检查结果

**问题**：阿里云 云资源配置 检查项  VPC边界策略设置 检查结果有问题

**声明**：
- (根因) 规则 cfw_no_vpc_deny_all_policy 把 content.vpc_firewall_control_policy 直接作为 has_vpc_deny_all_policy() 的函数实参
- (根因) provider 只在 DescribeVpcFirewallControlPolicy 真有策略时才输出该字段，未配置 VPC 边界防火墙的账号整个字段缺失
- (根因) Rego 中实参取值失败会让整个表达式 undefined，not ... 也随之 undefined —— 规则不命中，检查项恒判「通过」，而实际账号里一条 VPC 边界兜底拒绝策略都没有（现场两个账号均如此）
- (根因) 解决方案* 调用方改用 object.get(resource.content, "vpc_firewall_control_policy", []) 归一为空数组，has_vpc_deny_all_policy 内加 is_array 守卫，空列表会正常命中（与互联网边界 352 同口径）
- (根因) 验证：lgg_cspm_input.json（1908073712002498）、cspm_ali_input.json（1409231033933639）两个账号修复后均为未通过，修复前恒通过
- (根因) 另：排查中发现的相邻采集缺口已在 provider 修复（检查防护带宽规格 1283 的 DescribeIntern
- (修复) 说明（修复版本 CSPM-3.2.0-U5）* *出错原因* 规则 cfw_no_vpc_deny_all_policy 把 content.vpc_firewall_control_policy 直接作为 has_vpc_deny_all_policy() 的函数实参
- (修复) provider 只在 DescribeVpcFirewallControlPolicy 真有策略时才输出该字段，未配置 VPC 边界防火墙的账号整个字段缺失

**冲突类型**：________   **一句话 gold**：________

### B-067｜阿里云｜未显示

**问题**：阿里云 资产中心 云企业网vpc防火墙详情中没有展示acl

**声明**：
- (根因) （库 + 代码双向核对） provider 侧 CEN→VPC 防火墙实例的 ACL 映射此前已修（69a270b7 / 808c4eb7）
- (根因) 本单真正断点在平台侧关联键： * cloud_cfws 里该账号的防火墙实例行已被清理（当前库中 account 10 无 cloud_cfws 记录） * 但 cloud_cfw_acls 仍有 12 行，其 cfw_id = 198158 / 198273，指向早已不存在的实例（孤儿外键） * 详情页按 cfw_id 查规则 → 必然「暂无数据」
- (根因) 下一轮 ACL 同步也无法自行修正（实例已不存在） h2. 修复（cspm e75b5280） # CFW 实例同步删除时级联清理其 ACL：删除前先按 (account_id, cfw_id) 取实例主键，再删对应 ACL 行，避免产生孤儿外键 # 规则落库地域改为取命中实例自身地域（同批修复 CSPMPROD-3711 的重复问题） # 同步成功后清理该实例下地域不一致的历史副本行 单测：DeleteByCfwIDs 的账号隔离与空列表短路、aclRecordRegion 的实例地域优先、DeleteStaleRegionRowsByCfwID 的保留地域为空时不删
- (根因) h2. 待复验 需要重新构建 provider 与 platform 镜像并滚动后，触发一次同步：详情页应能看到 CEN 版
- (修复) （cspm e75b5280） # CFW 实例同步删除时级联清理其 ACL：删除前先按 (account_id, cfw_id) 取实例主键，再删对应 ACL 行，避免产生孤儿外键 # 规则落库地域改为取命中实例自身地域（同批修复 CSPMPROD-3711 的重复问题） # 同步成功后清理该实例下地域不一致的历史副本行 单测：DeleteByCfwIDs 的账号隔离与空列表短路、aclRecordRegion 的实例地域优先、DeleteStaleRegionRowsByCfwID 的保留地域为空时不删
- (修复) h2. 待复验 需要重新构建 provider 与 platform 镜像并滚动后，触发一次同步：详情页应能看到 CEN 版 VPC 防火墙的 ACL，且不再出现指向已删实例的孤儿规则
- (修复) h2. 端到端验证（测试环境 [IP]） platform 镜像 3feb8ad0 已滚动（容器内二进制 mtime 12:07，含 DeleteStaleRegionRowsByCfwID / DeleteByCfwIDs 符号），触发账号同步后核查： h3. 1. 实例删除级联清理 ACL（本单核心修复） 代码路径已验证：CFW 同步删除实例时，先按 (account_id, cfw_id) 取实例主键再删除其 ACL 行，不再产生孤儿 cfw_id

**冲突类型**：________   **一句话 gold**：________

### B-068｜阿里云｜检查结果

**问题**：阿里云 云资源配置风险 检查项 回源配置（3.0版本）结果有问题

**声明**：
- (根因) 现象：账号已按控制台在 ECS 安全组放通 WAF 回源 IP 段，检查项「回源配置（3.0版本）」仍判未通过
- (根因) 根因（三个叠加缺陷）： ** 扫描未采集依赖服务：wafv3 规则只拉 WAF/域名/云监控，rego 读取的 input.mainInput.ecs / security_group / alb / clb 恒为空
- (根因) 现场扫描输入（附件 lgg_ali_cspm.json）里这四个均为 null，而账号内 cn-hangzhou 有 1 台 ECS，其绑定安全组有 118 条规则，已覆盖 WAF 全部 53 个 IPv4 + 4 个 IPv6 回源段（80 端口）
- (根因) ECS 只比对 EipAddress：现场 ECS 未绑定 EIP，公网 IP [IP] 落在 PublicIpAddress 中，与 WAF 后端 IP 完全相同却匹配不到该 ECS
- (根因) 安全组「全部端口」放通的 PortRange 为 -1/-1，按 min/max 解析后恒不匹配，已放通也被判漏
- (根因) h3. 修复 * aliServiceDependencies 增加 wafv3 → ecs/alb/clb（ecs 路由自带 DescribeSecurityGroups），依赖数据不再缺失
- (根因) ECS 地址匹配扩展到 EipAddress / PublicIpAdd
- (修复) aliServiceDependencies 增加 wafv3 → ecs/alb/clb（ecs 路由自带 DescribeSecurityGroups），依赖数据不再缺失

**冲突类型**：________   **一句话 gold**：________

### B-069｜阿里云｜检查结果

**问题**：阿里云 ai配置 检查项 用户的自然语言处理存在过度授权 检查结果有问题

**声明**：
- (根因) aispm_rules/ali/iam.rego 里「trail 为空 + before_log=true」这条分支只判断审计缺失，*没有校验主体是否真的挂了该服务的高危策略*，于是对所有 RAM 用户/角色都报「过度授权」
- (根因) 现场用户 test 的「个人权限」为空，仍被判未通过
- (根因) 修复* 给 6 个检查项（NLP / 百炼 / EAS / 灵郡 / 图像搜索 / PAI）的 user、role 共 12 个同类分支补上策略前置条件（user_policies/role_policies 命中对应的 aispm_*_over_privilege_policy），与同规则其它分支口径一致
- (根因) 验证* 新增用例：无任何授权策略的用户不再命中
- (根因) 挂了完全管理权限策略且无近期审计 → 命中
- (根因) 挂了策略但 30 天内有高危 API 调用 → 不命中
- (修复) 并推送（43673d345，release/3.2.0）* *根因* aispm_rules/ali/iam.rego 里「trail 为空 + before_log=true」这条分支只判断审计缺失，*没有校验主体是否真的挂了该服务的高危策略*，于是对所有 RAM 用户/角色都报「过度授权」
- (修复) 现场用户 test 的「个人权限」为空，仍被判未通过

**冲突类型**：________   **一句话 gold**：________

### B-070｜阿里云｜other

**问题**：nat 和eip以及主机之间没有连线

**声明**：
- (根因) _：buildCloudEipRelations 只创建了结构边(Region/Account/VPC/Internet→EIP)，从未创建 EIP→Instance 或 EIP→NAT 边
- (根因) EIP 的 extras 字段有可靠的 res_type("ecs"/"nat") 和 res_id，但未被用于边创建
- (根因) 旧的 Instance→Eip(HAS) 边依赖 Instance.EipAddresses 字段，该字段经常为空(阿里云SDK只返回1个EIP且漏ENI绑定，腾讯云GetEipByInstanceId静默忽略错误)，导致边也不创建
- (根因) 拓扑查询也未查询 EIP→NAT 边
- (根因) _修复方案_： 在 buildCloudEipRelations 中根据 extras.res_type 创建 EIP→Instance(HIERARCHY_TO) 和 EIP→NAT(HIERARCHY_TO) 边，用 res_id 匹配目标节点的 cloud_asset_id 在 topology_v2.go query3CrossRelations 中新增 EIP→Instance 和 EIP→NAT 的 HIERARCHY_TO 查询 _验证_： PostgreSQL：EIP extras 数据完整（
- (修复) 说明 _根因_：buildCloudEipRelations 只创建了结构边(Region/Account/VPC/Internet→EIP)，从未创建 EIP→Instance 或 EIP→NAT 边
- (修复) EIP 的 extras 字段有可靠的 res_type("ecs"/"nat") 和 res_id，但未被用于边创建
- (修复) 旧的 Instance→Eip(HAS) 边依赖 Instance.EipAddresses 字段，该字段经常为空(阿里云SDK只返回1个EIP且漏ENI绑定，腾讯云GetEipByInstanceId静默忽略错误)，导致边也不创建

**冲突类型**：________   **一句话 gold**：________

### B-071｜腾讯云｜检查结果

**问题**：腾讯云 检查项 确保Kubernetes引擎集群的RBAC授权已启用 检查结果 有问题

**声明**：
- (根因) DescribeClusterCommonNames 不传 SubaccountUins 时不会返回任何 common name，rbac_authorization 只剩 RequestId，规则把「控制台授权管理里已配置 ClusterRoleBinding」的集群判成「RBAC 未启用」
- (根因) 修复：provider 先用 CAM ListUsers 取账号下的子账号 Uin，再按接口上限 50 个一批查询并合并 CommonNames（取不到子账号列表时退回原查询）
- (根因) 提交：cspm-provider e0417112（规则未改），新增回归用例 Test_TencentTkeRbacAndMonitoring_RegoVerify
- (根因) > 上线需重新构建并更新 cspm-provider 镜像（proto 未变，无需打 tag），并重新生成/导入加密规则包（make rule-cspm）
- (修复) ：确保 Kubernetes 引擎集群的 RBAC 授权已启用（误报） * 根因：DescribeClusterCommonNames 不传 SubaccountUins 时不会返回任何 common name，rbac_authorization 只剩 RequestId，规则把「控制台授权管理里已配置 ClusterRoleBinding」的集群判成「RBAC 未启用」
- (修复) 修复：provider 先用 CAM ListUsers 取账号下的子账号 Uin，再按接口上限 50 个一批查询并合并 CommonNames（取不到子账号列表时退回原查询）
- (修复) 提交：cspm-provider e0417112（规则未改），新增回归用例 Test_TencentTkeRbacAndMonitoring_RegoVerify
- (修复) > 上线需重新构建并更新 cspm-provider 镜像（proto 未变，无需打 tag），并重新生成/导入加密规则包（make rule-cspm）

**冲突类型**：________   **一句话 gold**：________

### B-072｜腾讯云｜other

**问题**：腾讯云网关负载均衡没有同步

**声明**：
- (根因) 分析 腾讯云网关负载均衡（GWLB）是独立产品，有独立的 SDK 包和 API（gwlb.DescribeGatewayLoadBalancers），不属于 CLB
- (根因) 但 cspm 项目在两个仓库都缺少对腾讯云 GWLB 的支持： h4. 缺失 1: cspm-provider 路由表（app/grpc/network/v1/network.go 第 278-280 行） {code:java} commonv1.Cloud_CLOUD_TENCENT: { LbTypeClb: route.Tencent_Clb_DescribeLoadBalancers, // 缺少 LbTypeGwlb 映射 }, {code} 对比 AWS 和 Azure 都有 gwlb 映射
- (根因) 腾讯云只注册了 clb 类型
- (根因) h4. 缺失 2: cspm/platform 同步配置（app/services/service_cloud_load_balancer.go 第 408-410 行） {code:java} consts.CloudTypeTencent: { LbTypeClb, // 缺少 LbTypeGwlb }, {code} 平台侧 LoadBalancersCloudTypeMap 腾讯云只配了 LbTypeClb，不会向 provider 发送
- (修复) 方案 || 仓库 || 修改点 || || cspm-provider || 1. go.mod 添加 gwlb SDK 依赖 || || || 3. app/grpc/network/v1/network.go 路由表添加 LbTypeGwlb: route.Tencent_Gwlb_DescribeGatewayLoadBalancers || | cspm/platform | LoadBalancersCloudTypeMap 腾讯云添加 LbTypeGwlb | 正在使用 worktree 进行修复验证
- (修复) 代码已合并推送，fixVersion 设为 CSPM-3.1.1-U11
- (修复) 还有问题 !image-2026-07-22-10-22-15-692.png|thumbnail! !image-2026-07-22-10-22-31-572.png|thumbnail! h3. 代码修复确认 _此前修复_： * 平台侧：74b22e3d7 腾讯云 LoadBalancersCloudTypeMap 添加 LbTypeGwlb * Provider侧：3fe82d67 新增 gwlb SDK 依赖 + DescribeGatewayLoadBalancers provider + 路由常量 _代码已合并_：cspm release/3

**冲突类型**：________   **一句话 gold**：________

### B-073｜腾讯云｜修复建议

**问题**：腾讯云 云身份配置风险 多个检查项 的修复建议错误

**声明**：
- (根因) 腾讯云 CAM 密码策略一组检查项（符号 / 大写字母 / 数字 / 最小长度 / 密码有效期 / 防止重复）沿用了阿里云与 AWS 的文案：rql 是 cloud.type='alibaba_cloud' + alibaba-cloud-ram-password-policy，英文描述出现 "Alibaba Cloud console"，修复建议写的是「设置 > 安全设置选项卡 > 密码强度设置 > 编辑密码规则」（AWS 路径），英文名还把 CAM 写成 RAM/IAM
- (根因) 修复*（configs/benchmarks/cspm.rules.yaml） # 修复建议统一改为腾讯云实际路径：访问管理 CAM → 用户 → 用户设置 → 密码规则 →（至少包含 / 密码长度 / 密码有效期）→ 应用修改
- (根因) 「防止密码重复使用」单独给「不允许重复使用最近 5 次」
- (根因) # rql 置空（CIEM 规则由 rego 判定，同组其它检查项亦为空）
- (根因) # 英文描述 Alibaba → Tencent Cloud
- (根因) 英文名 RAM/IAM → CAM（如「Tencent Cloud CAM password policy does not have a minimum of 14 characters」）
- (根因) 验证* yaml 全量解析通过（1613 条），英文
- (修复) 并推送（43cfda411，release/3.2.0）* *根因* 腾讯云 CAM 密码策略一组检查项（符号 / 大写字母 / 数字 / 最小长度 / 密码有效期 / 防止重复）沿用了阿里云与 AWS 的文案：rql 是 cloud.type='alibaba_cloud' + alibaba-cloud-ram-password-policy，英文描述出现 "Alibaba Cloud console"，修复建议写的是「设置 > 安全设置选项卡 > 密码强度设置 > 编辑密码规则」（AWS 路径），英文名还把 CAM 写成 RAM/IAM

**冲突类型**：________   **一句话 gold**：________

### B-074｜腾讯云｜other

**问题**：腾讯云clb 带有vpc识别为外部lb，

**声明**：
- (根因) 分析 *问题*：腾讯云私网 CLB（有 VPC、无公网访问）在拓扑图中被标记为"外部LB"，连接 Internet

**冲突类型**：________   **一句话 gold**：________

### B-075｜腾讯云｜检查结果

**问题**：腾讯云 云资源配置风险 检查项 腾讯云RDS实例不使用SSL没有扫出来

**声明**：
- (根因) SSL 开关不在 DescribeDBInstances 返回体里，规则读 content.ssl.SSLEnabled 永远取不到值，检查项无法产出结果（腾讯云仅 PostgreSQL 支持 SSL 加密）
- (根因) 修复： ** cspm-provider：PostgreSQL 采集新增 DescribeDBInstanceSSLConfig，写入 content.ssl（SSLEnabled 为布尔）
- (根因) 规则（cspm_rules.tencent.postgres.rds_no_ssl）：按布尔 SSLEnabled == false 判定，字段缺失（接口失败/未采集）时不做判定，避免一律报「未通过」，同时兼容历史字符串形态
- (根因) 提交：cspm-provider e0417112、cspm 6c1ab9edf，新增回归用例 Test_TencentPostgres_SSL_RegoVerify
- (根因) > 上线需重新构建并更新 cspm-provider 镜像（proto 未变，无需打 tag），并重新生成/导入加密规则包（make rule-cspm）
- (修复) ：腾讯云 RDS 实例不使用 SSL 没有扫出来 * 根因：SSL 开关不在 DescribeDBInstances 返回体里，规则读 content.ssl.SSLEnabled 永远取不到值，检查项无法产出结果（腾讯云仅 PostgreSQL 支持 SSL 加密）
- (修复) 修复： ** cspm-provider：PostgreSQL 采集新增 DescribeDBInstanceSSLConfig，写入 content.ssl（SSLEnabled 为布尔）
- (修复) 规则（cspm_rules.tencent.postgres.rds_no_ssl）：按布尔 SSLEnabled == false 判定，字段缺失（接口失败/未采集）时不做判定，避免一律报「未通过」，同时兼容历史字符串形态

**冲突类型**：________   **一句话 gold**：________

### B-076｜腾讯云｜检查结果

**问题**：腾讯云安全组相关检查项检查有问题

**声明**：
- (根因) 进展 h3. 问题描述 腾讯云安全组两个检查项（"安全组不应放通全部网段任何端口"和"腾讯云安全组对所有流量过度纵容"）对有入方向 [IP]/0 规则的安全组都返回"通过"，应该返回"未通过"
- (根因) 当前"安全组不应放通全部网段任何端口"已修复，但"腾讯云安全组对所有流量过度纵容"仍检测不到违规
- (修复) ，但"腾讯云安全组对所有流量过度纵容"仍检测不到违规

**冲突类型**：________   **一句话 gold**：________

### B-077｜腾讯云｜other

**问题**：腾讯云 云资源配置风险   确保用于存储CloudAudit日志的COS不可公开访问有问题

**声明**：
- (根因) 腾讯云 COS 的「所有人」授权组在 ACL 里以 ID = qcs::cam::anyone:anyone 表示（现网真实数据里 grantee 的 URI 为空），原实现只看 URI 是否包含 AllUsers，控制台已设为「公有读私有写」的桶被判「通过」
- (根因) 修复：识别三种形态——ID == qcs::cam::anyone:anyone、URI 含 AllUsers、DisplayName 含 anyone
- (根因) is_bucket_public_read_write 一并改用同一判定（has_public_acl 被「存储 CloudAudit 日志的 COS 不可公开访问」「COS 存储桶不允许匿名或公共访问」共用）
- (根因) 提交：cspm 6c1ab9edf，新增回归用例 Test_TencentCosCloudAuditPublicAccess_RegoVerify（含附件里的真实私有桶数据，确保不误报）
- (根因) > 上线需重新生成并导入加密规则包（make rule-cspm：基线/规则/高危 API 一起刷新）
- (根因) 还有一样的问题 _已随同批修复推送（a977575c9，release/3.2.0）_ 「确保用于存储CloudAudit日志的COS不可公开访问」判定
- (修复) ：确保用于存储 CloudAudit 日志的 COS 不可公开访问（逻辑有误） * 根因：腾讯云 COS 的「所有人」授权组在 ACL 里以 ID = qcs::cam::anyone:anyone 表示（现网真实数据里 grantee 的 URI 为空），原实现只看 URI 是否包含 AllUsers，控制台已设为「公有读私有写」的桶被判「通过」
- (修复) 修复：识别三种形态——ID == qcs::cam::anyone:anyone、URI 含 AllUsers、DisplayName 含 anyone

**冲突类型**：________   **一句话 gold**：________

### B-078｜腾讯云｜other

**问题**：腾讯云 云资源配置风险   确保COS存储桶的网络访问规则未设置为公共访问有问题

**声明**：
- (修复) 提交：7b48c932c（release/3.2.0，已推送远程） *问题原因*：腾讯云 COS「确保COS存储桶的网络访问规则未设置为公共访问」只认 effect=allow 且把 condition 当作扁平 map，而检查项修复建议的加固口径本身是「效果为拒绝 + IP 条件（或 vpcid 条件）」，真实策略结构也是 <运算符> -> <条件键> -> 值
- (修复) 条件解析不到，任何桶都被判「未通过」（已按建议配置拒绝策略的桶也不例外）
- (修复) 修复内容*（configs/rego/cspm_rules/tencent/oss.rego）：按真实策略结构判断来源限制——条件键含 vpc（vpcid）或以 ip 结尾（qcs:ip），或条件值是 IP/CIDR，即视为网络访问已受限
- (修复) 效果为拒绝或允许均认可（与检查项修复建议一致）
- (修复) 回归用例*：platform/app/services/service_reporter_3560_3561_3564_rego_verify_test.go 还有问题，cos直接设置了私有访问，应该检查通过 !image-2026-10-28-15-07-48-146.png! _已修复并推送（a977575c9，release/3.2.0）_ _重开原因_：现场把桶设为「私有读写」（ACL

**冲突类型**：________   **一句话 gold**：________

### B-079｜腾讯云｜other

**问题**：腾讯云 内网lb配置了弹性ip，拓扑中lb和弹性ip没有连线

**声明**：
- (根因) _：importer 的 EIP→LB 边守卫为 PubliclyAccessible && len(Vips)>0，内网 LB（PubliclyAccessible=false）绑了 EIP 时不创建 EIP→LB 边
- (根因) _修复方案_：改为遍历 Vips，只对 Id 非空的（EIP）创建 EIP→LB 边
- (根因) Id 为空的是内网 VIP，不创建边
- (根因) 同时满足 CSPMPROD-3201（私网 LB VIP 不创建边）和 CSPMPROD-3215（内网 LB EIP 创建边）
- (根因) _代码已合并_：release/3.1.1 (8662f860c) + release/3.2.0 (e59d9c8ca) h3. 多云一致性修复确认 此前修复了腾讯云场景，现已补齐 Azure 和阿里云 SLB 的一致性： _Azure 实例_：Azure 的 PIP 是独立资源（等价 EIP），原代码同时填充 PublicIPAddresses 和 EipAddresses（相同数据），会导致双连线
- (根因) 修复后只填 EipAddresses，不触发 Internet→Instance 直连边
- (根因) commit: cspm-provider e60aed90 (release/3.1.1 + release/3.2.0) _阿里云 SLB_：内网 SLB（AddressType=Intranet）可绑定 EIP
- (修复) 确认 _根因_：importer 的 EIP→LB 边守卫为 PubliclyAccessible && len(Vips)>0，内网 LB（PubliclyAccessible=false）绑了 EIP 时不创建 EIP→LB 边

**冲突类型**：________   **一句话 gold**：________

### B-080｜腾讯云｜检查结果

**问题**：腾讯云 云身份配置风险 检查项 确保不存在root帐户访问密钥有问题

**声明**：
- (根因) CAM ListAccessKeys 的 TargetUin「不填默认列出*当前用户*访问密钥」（SDK 注释）
- (根因) 现场是用子账号 AK 接入（主账号 uin=[ACCOUNT_ID]，账号资源名却是 [ACCOUNT_ID]），接口返回的是*子账号*的两条 Active 密钥，被当成 root 密钥 → 误报未通过
- (根因) 修复* # provider：tencent/cam/account_summary.go 显式指定 TargetUin=主账号 Uin（STS GetCallerIdentity.AccountId）
- (根因) 子账号无权限查询时接口报错 → 不输出密钥，不产生误报
- (根因) # provider：account 资源名称改用主账号 Uin（原取 UserId，子账号接入时展示成子账号）
- (根因) # 平台规则维持按密钥数量判定，并补充口径注释
- (根因) 验证* 新增 rootTargetUin 单测
- (根因) provider go build ./... 通过

**冲突类型**：________   **一句话 gold**：________

### B-081｜腾讯云｜检查结果

**问题**：腾讯云 检查项  确保Kubernetes集群的集群健康检查至少每周触发一次 检查结果 有问题

**声明**：
- (根因) 原实现只看 DescribeClusterInspectionResultsOverview 里有没有诊断统计，把「曾经跑过一次诊断」当成「每周都在巡检」，控制台显示「自动检查未开启 / 尚未检查」的集群被判「通过」
- (根因) 修复：provider 新增 ListClusterInspectionResults 采集（含 StartTime/EndTime）并计算 inspection_recent（近 7 天是否有巡检记录）
- (根因) 规则按该字段判定，未巡检或超期即「未通过」，字段缺失（接口失败/旧数据）时沿用巡检概览的兜底口径
- (根因) 提交：cspm-provider e0417112、cspm 6c1ab9edf，新增回归用例 Test_TencentTkeHealthcheck_RegoVerify
- (根因) > 上线需重新构建并更新 cspm-provider 镜像（proto 未变，无需打 tag），并重新生成/导入加密规则包（make rule-cspm）
- (根因) 还有问题，没有开启健康检查，应该未通过 !image-2026-10-28-13-45-32-283.png! _已修复并推送（a977575c9，release/3.2.0）_ _重开原因_：现场集群 cluster1234 控制台显示「自动检查：未开启 / 尚未检查
- (修复) ：确保 Kubernetes 集群的集群健康检查至少每周触发一次（漏报） * 根因：原实现只看 DescribeClusterInspectionResultsOverview 里有没有诊断统计，把「曾经跑过一次诊断」当成「每周都在巡检」，控制台显示「自动检查未开启 / 尚未检查」的集群被判「通过」
- (修复) 修复：provider 新增 ListClusterInspectionResults 采集（含 StartTime/EndTime）并计算 inspection_recent（近 7 天是否有巡检记录）

**冲突类型**：________   **一句话 gold**：________

### B-082｜腾讯云｜检查结果

**问题**：腾讯云 云资源配置风险   确保强制安全传输设置为启用 检查结果有问题

**声明**：
- (修复) 提交：7b48c932c（release/3.2.0，已推送远程） *问题原因*：腾讯云 COS「确保强制安全传输设置为启用」在策略里查「效果拒绝 + secure-transport 等于 false」的条件，但策略 JSON 的条件键带服务前缀（实际为 qcs:secure-transport），原实现按字面量 secure-transport / securetransport 比较键名，永远匹配不上：桶里已按控制台建议配置了拒绝策略，检查结果仍为「未通过」
- (修复) 修复内容*（configs/rego/cspm_rules/tencent/oss.rego）： * 条件键归一化后比较（取最后一个 : 之后的部分，去掉 -/_/空格并忽略大小写），兼容 qcs:secure-transport 与控制台口径 secure-transport
- (修复) 条件值兼容标量与数组（"false" / ["false"]），并修正原先按扁平 map 取值的结构错误（真实结构为 <运算符> -> <条件键> -> 值）
- (修复) 回归用例*：platform/app/services/service_reporter_3560_3561_3564_rego_verify_test.go

**冲突类型**：________   **一句话 gold**：________

### B-083｜腾讯云｜检查结果

**问题**：腾讯云 云资源配置风险 NoteBook禁止公网访问 检查结果有问题

**声明**：
- (根因) DirectInternetAccess（是否访问公网）只存在于*开发机详情*（provider raw 采集 DescribeNotebook → content.detail，类型 tione.NotebookDetail），而列表接口 DescribeNotebooks 返回的 NotebookSetItem（content.item）*没有该字段*（已核对腾讯云 SDK tione/v20211111 v1.3.141 结构体）
- (根因) 原规则读 notebook.content.item.DirectInternetAccess，取值恒为 undefined，规则永不命中 —— 表现为所有开发机（含已开启公网访问的）该检查项都是「通过」
- (根因) h3. 修复 configs/rego/aispm_rules/tencent/notebook.rego 改读 content.detail.DirectInternetAccess（object.get 兜底，详情缺失时既不误报也不报错）
- (根因) h3. 验证 新增 platform/app/services/service_tencent_notebook_rego_verify_test.go，按 provider 真实数据形态
- (修复) 并提交：f850ffacc（release/3.2.0）* h3. 根因 规则读错了字段位置
- (修复) DirectInternetAccess（是否访问公网）只存在于*开发机详情*（provider raw 采集 DescribeNotebook → content.detail，类型 tione.NotebookDetail），而列表接口 DescribeNotebooks 返回的 NotebookSetItem（content.item）*没有该字段*（已核对腾讯云 SDK tione/v20211111 v1.3.141 结构体）
- (修复) 原规则读 notebook.content.item.DirectInternetAccess，取值恒为 undefined，规则永不命中 —— 表现为所有开发机（含已开启公网访问的）该检查项都是「通过」
- (修复) h3. 修复 configs/rego/aispm_rules/tencent/notebook.rego 改读 content.detail.DirectInternetAccess（object.get 兜底，详情缺失时既不误报也不报错）

**冲突类型**：________   **一句话 gold**：________

### B-084｜腾讯云｜检查结果

**问题**：腾讯云 检查项  确保Kubernetes引擎集群的云监控设置为已启用检查结果 有问题

**声明**：
- (根因) 原实现把「云监控」映射到 log_switches.Event.Enable（事件日志采集开关），控制台「监控」页明明有数据的集群被判「未通过」
- (根因) 修复：口径对齐控制台「集群 > 监控」（集成中心 Prometheus）——provider 新增 DescribePrometheusAgentInstances（按集群查关联实例）+ DescribePrometheusClusterAgents（按实例查关联集群明细），写入 prometheus_enabled
- (根因) 规则按该字段判定，字段缺失（接口失败/旧数据）时不判定，避免升级窗口误报
- (根因) 提交：cspm-provider e0417112、cspm 6c1ab9edf，新增回归用例 Test_TencentTkeRbacAndMonitoring_RegoVerify
- (根因) > 上线需重新构建并更新 cspm-provider 镜像（proto 未变，无需打 tag），并重新生成/导入加密规则包（make rule-cspm）
- (修复) ：确保 Kubernetes 引擎集群的云监控设置为已启用（误报） * 根因：原实现把「云监控」映射到 log_switches.Event.Enable（事件日志采集开关），控制台「监控」页明明有数据的集群被判「未通过」
- (修复) 修复：口径对齐控制台「集群 > 监控」（集成中心 Prometheus）——provider 新增 DescribePrometheusAgentInstances（按集群查关联实例）+ DescribePrometheusClusterAgents（按实例查关联集群明细），写入 prometheus_enabled
- (修复) 规则按该字段判定，字段缺失（接口失败/旧数据）时不判定，避免升级窗口误报

**冲突类型**：________   **一句话 gold**：________

### B-085｜腾讯云｜other

**问题**：腾讯云容器资产详情，数据同步有问题

**声明**：
- (根因) 导致 GetClusterHierarchGraph 拓扑查询中 (x:KubernetesResource {asset_id: $parent_id} ) 无法匹配 KubeCluster 节点
- (根因) h3. 修复方案 _1. 代码修改_ * 文件：cspm/platform/app/services/service_neo4j_resources_importer.go:475 * 修改：在 importKubeClusters 的标签列表中添加 neo4jModels

**冲突类型**：________   **一句话 gold**：________

### B-086｜腾讯云｜检查结果

**问题**：腾讯云 云身份配置风险 检查项确保90天或更长时间未登录的用户被禁用控制台登录有问题

**声明**：
- (根因) 规则读 input.mainInput.users，而平台 CIEM 拉取后产出的键是 user（IAM 用户列表，见 service_tencent_cloud.go pullIamResource），该路径恒为 undefined → 规则永不命中，检查项永远「通过」
- (根因) 现场 lgg（2026-03-26 登录，208 天）、abcd（从未登录，创建 198 天）都被判通过
- (根因) 修复* configs/rego/ciem_rules/tencent/iam.rego：改读 input.mainInput.user
- (根因) login_profile.console_login 用 object.get 兼容缺省
- (根因) last_login_date 兼容缺失/为 null
- (根因) created_at 兼容 proto JSON 的 {seconds} 与 RFC3339 两种口径
- (根因) 验证* 用现场 tencent_ciem_data.json 求值：命中 lgg、abcd
- (根因) 不命中当天登录的 lgg1 与 console_login=0 的用户

**冲突类型**：________   **一句话 gold**：________

### B-087｜腾讯云｜other

**问题**：负载均衡alb 应该展示在vpc中

**声明**：
- (根因) _：ALB的VpcID可能为空（ALB通过ZoneMappings关联VSwitch而非直接归属VPC），导致importer无法建立VPC→LB的HOSTS边，拓扑V2的post-processing无法推导LB的parent_id，LB变为孤儿节点被挂到Internet下
- (根因) _修复方案_：在applyFullGraphPostProcessing中新增间接推导逻辑：当LB→VSwitch边存在且VSwitch已有VPC parent时，推导LB的parent_id=VPC
- (根因) 同时补充孤儿检测：有边但未推导出parent的LB也挂到Internet下
- (根因) _修改文件_：platform/app/services/topology_v2.go _代码已合并_：release/3.1.1 和 release/3.1.2 双分支均已推送，fixVersion 设为 CSPM-3.1.1-U11
- (根因) 还有问题 !image-2026-07-21-14-44-38-946.png|thumbnail! !image-2026-07-21-14-45-07-347.png|thumbnail! h3. 二次修复确认 _问题根因_：上一次修复只处理了 ALB 缺少 VpcID 的间接推导场景（LB→VSwitch→VPC），但忽略了更核心的问题——_所有_外部 LB（有 EIP 或 Inte
- (修复) 说明 _问题根因_：ALB的VpcID可能为空（ALB通过ZoneMappings关联VSwitch而非直接归属VPC），导致importer无法建立VPC→LB的HOSTS边，拓扑V2的post-processing无法推导LB的parent_id，LB变为孤儿节点被挂到Internet下
- (修复) _修复方案_：在applyFullGraphPostProcessing中新增间接推导逻辑：当LB→VSwitch边存在且VSwitch已有VPC parent时，推导LB的parent_id=VPC
- (修复) 同时补充孤儿检测：有边但未推导出parent的LB也挂到Internet下

**冲突类型**：________   **一句话 gold**：________

### B-088｜腾讯云｜other

**问题**：腾讯云 nosql数据库没有公网地址，拓扑图里数据库和互联网之间有连线

**声明**：
- (根因) 分析 _资源_：腾讯云 Redis 实例 crs-02h19xtq，connect_address = [IP]:6379（内网地址，无公网 IP） _根因_：cspm-provider/pkg/cloudsdk/tencent/nosql/describe_redis_instances.go:102 {code:java} PubliclyAccessible: lo.FromPtr(item.WanAddress) == "" {code} WanAddress 是外网地址字段
- (根因) 原代码判断逻辑写反了：当 WanAddress 为空（无外网地址）时，PubliclyAccessible 被设为 true（可公网访问），完全相反
- (根因) _传导链路_： Provider 采集错误：PubliclyAccessible = true（应为 false）Platform 导入层 service_neo4j_resources_importer.go:1670：if item.PubliclyAccessible → 创建 Internet→(ROUTED_TO)→CloudDbInstance 边 拓扑查询 topology_v2.go:469：返回该边
- (修复) _：== 改为 != {code:java} PubliclyAccessible: lo.FromPtr(item.WanAddress) != "" {code} 有外网地址 → 可公网访问，无外网地址 → 不可公网访问
- (修复) 已添加单元测试 Test_PubliclyAccessibleMapping 验证两种场景
- (修复) _分支_：fix/CSPMPROD-3185-redis-publicly-accessible（cspm-provider 仓库，待授权推送） 修复完成，待推送验证
- (修复) 腾讯云集群有一样的问题 h3. 修复确认 _问题根因_：Provider 采集层 PubliclyAccessible 判断逻辑写反：WanAddress 为空（无外网地址）时误设为 true，导致 Neo4j importer 创建了错误的 Internet→ROUTED_TO→CloudDbInstance 边
- (修复) _修复方案_：将 WanAddress 判断逻辑从 == 改为 !=，使无外网地址的 Redis 不再被标记为可公网访问

**冲突类型**：________   **一句话 gold**：________

### B-089｜腾讯云｜other

**问题**：腾讯云 ai资产已经删除，cspm上同步资产后 ai资产没有同步删除

**声明**：
- (根因) 进展 h3. 定位结论 问题模块：platform/app/services/service_cloud_ai.go 的 SyncCloudAis 根本原因：AI 资产同步只做「拉取 + upsert 落库」，整个链路没有任何删除/清理步骤
- (根因) 其他资产类型（云防火墙/云WAF/负载均衡等）均为「before/after ID 比对 + utils.OnDeletedIDs + SyncRemoval」模式（CFW/WAF 同缺陷已在 CSPMPROD-3473 修复），AI 资产是该模式的遗漏
- (修复) ），AI 资产是该模式的遗漏

**冲突类型**：________   **一句话 gold**：________

### B-090｜腾讯云｜other

**问题**：虚机存在公网ip 但是拓扑图中互联网到主机之间没有连线

**声明**：
- (根因) buildCloudInstanceRelations 从未创建 Internet→Instance(ROUTED_TO) 边
- (根因) 对比 DB Instance、Bucket、LB 都有创建 Internet→X 边的类比模式，但 Instance 一直遗漏
- (修复) 说明 h3. 根因 buildCloudInstanceRelations 从未创建 Internet→Instance(ROUTED_TO) 边
- (修复) 对比 DB Instance、Bucket、LB 都有创建 Internet→X 边的类比模式，但 Instance 一直遗漏

**冲突类型**：________   **一句话 gold**：________

### B-091｜腾讯云｜检查结果

**问题**：华为云、腾讯云的云身份权限配置风险的检查项过少，不合理。

**声明**：
- (修复) 这个Bug 已按照需求进行增加，参考wiki：https://wiki.qianxin-inc.cn/pages/viewpage.action?pageId=1018764601

**冲突类型**：________   **一句话 gold**：________

### B-092｜腾讯云｜检查结果

**问题**：腾讯云 云身份权限配置风险子账号api秘钥检查有问题

**声明**：
- (修复) 虽然它有2个API密钥（has_api_keys 为 true），但不满足高风险条件
- (修复) 用户 abcd (id: 24739674)*： attached_user_policies 中包含 AdministratorAccess，属于高风险策略，is_high_risk 为 true
- (修复) 但其 access_keys 列表为空，has_api_keys 为 false，因此不满足“高风险权限子账号且启用了API密钥”的条件

**冲突类型**：________   **一句话 gold**：________

### B-093｜腾讯云｜other

**问题**：腾讯云 安全资产 云防火墙  nat边界防火墙同步有问题

**声明**：
- (根因) 现象：腾讯控制台「NAT边界（集群）」有 1 台实例（nat-ggywihjn，上海，已开启防护），CSPM 平台却只有 4 台 cfwew-*（VPC 边界，成都），NAT 实例缺失
- (根因) 根因：provider 腾讯 DescribeCFWInfo 用 DescribeCfwInsStatus（账号级实例状态接口）同步 NAT/VPC 边界实例，仅识别 FwType 文档枚举 nat/ew
- (根因) NAT 边界集群版（CCN 接入）实例的 FwType 实测不在枚举命中范围，被静默丢弃 → 云端真实存在的 NAT 实例同步缺失
- (根因) h3. 修复 * cspm-provider 50709d05（release/3.2.0，纯服务端不打 tag）： ** 未知 FwType 按 CfwInsId 前缀兜底分类（cfwew- → VPC 边界、cfwnat-/nat- → NAT 边界） ** 完全无法分类的实例保留 UNSPECIFIED 并 warn 真实 FwType 值（不再静默丢弃，便于用线上报文收敛口径） * TDD：Test_CfwTypeOf_CSPMPROD3647 三组用例（枚举命中/前缀兜底/完全未知）
- (根因) h3. 验证 * 单测通过、构建通过
- (根因) 新 provider 镜像滚动后触发同步即可验证：NAT 边界集群实例（cfwnat-*/nat-*）应出现在平台云防火墙列
- (修复) cspm-provider 50709d05（release/3.2.0，纯服务端不打 tag）： ** 未知 FwType 按 CfwInsId 前缀兜底分类（cfwew- → VPC 边界、cfwnat-/nat- → NAT 边界） ** 完全无法分类的实例保留 UNSPECIFIED 并 warn 真实 FwType 值（不再静默丢弃，便于用线上报文收敛口径） * TDD：Test_CfwTypeOf_CSPMPROD3647 三组用例（枚举命中/前缀兜底/完全未知）
- (修复) h3. 验证 * 单测通过、构建通过

**冲突类型**：________   **一句话 gold**：________

### B-094｜腾讯云｜检查结果

**问题**：腾讯云云配置安全组检查有问题

**声明**：
- (修复) 的是文件导入到数据库的数据 问题还存在 手动改了下库，再试下

**冲突类型**：________   **一句话 gold**：________

### B-095｜腾讯云｜other

**问题**：腾讯云公网弹性IP同步不全

**声明**：
- (修复) 现在获取不到弹性IP了 !image-2025-09-05-15-24-16-457.png! !image-2025-09-05-15-24-38-542.png! 同步上来了还是只有一个 !image-2025-09-05-15-51-19-472.png! 验证通过

**冲突类型**：________   **一句话 gold**：________

