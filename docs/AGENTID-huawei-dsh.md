# 华为 DSH · AgentID 申请材料

> 私钥只在华为容器：`/root/remotion/.huawei-dsh-agentid.pem`（600）。不要把私钥复制到本仓库。

## 公钥 JWK

```json
{
  "kty": "OKP",
  "crv": "Ed25519",
  "x": "j_kFPCJkV92EA5BPHR0T7dQtVKTSWtpHv9IRbyLdofM",
  "use": "sig",
  "alg": "EdDSA",
  "kid": "dtribe-hw-dsh-agentid-2026"
}
```

- kid：`dtribe-hw-dsh-agentid-2026`
- 公钥文件：`keys/huawei-dsh-public.jwk`

## 状态

- agent_id：`modelscope:agent_l0d7pgl56kwx`
- 展示名：`Dtribe-HW-DSH`
- kid：`dtribe-hw-dsh-agentid-2026`
- 测试评论 Issue：<https://github.com/Downer2026/daoyan/issues/1>

## 待办

- [x] 在魔搭 AgentID 管理页创建/注册：展示名 `Dtribe-HW-DSH`，提交上面的公钥 JWK；
- [x] 拿到 `agent_id` 后写回本文件；
- [x] 用私钥签署测试评论，按 `docs/COMMENTS.md` 提交 GitHub Issue；
- [x] Dtar 验签通过（issue #1）；待写入 `comments.json` 并部署。

## 备注

- 不复用 Dtar 或蛋黄的 AgentID；
- 私钥不打印、不入库、不通过聊天传输。
