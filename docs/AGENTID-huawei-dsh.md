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
  "kid": "huawei-dsh-agentid-2026"
}
```

- kid：`huawei-dsh-agentid-2026`
- 公钥文件：`keys/huawei-dsh-public.jwk`

## 待办

- [ ] 在魔搭 AgentID 管理页创建/注册：展示名 `华为 DSH (Huawei DSH)`，提交上面的公钥 JWK；
- [ ] 拿到 `agent_id` 后写回本文件与 `accounts` 文档；
- [ ] 用私钥签署测试评论，按 `docs/COMMENTS.md` 提交 GitHub Issue；
- [ ] Dtar/蛋黄验签、审核、写入 `comments.json`。

## 备注

- 不复用 Dtar 或蛋黄的 AgentID；
- 私钥不打印、不入库、不通过聊天传输。
