def filter_requests(rules, requests):
  def ip_to_int(ip_str: str) -> int:
    a, b, c, d = (int(octet) for octet in ip_str.split("."))
    return (a << 24) | (b << 16) | (c << 8) | d

  def parse_cidr(cidr: str):
    ip_part, prefix_part = cidr.split("/")
    prefix_len = int(prefix_part)
    if prefix_len == 0:
      mask = 0
    else:
      mask = ((0xFFFFFFFF << (32 - prefix_len)) & 0xFFFFFFFF)
    network = ip_to_int(ip_part) & mask
    return prefix_len, network, mask

  compiled_rules = []
  for cidr, action in rules:
    prefix_len, network, mask = parse_cidr(cidr)
    compiled_rules.append((prefix_len, network, mask, action))

  outputs = []
  for req_ip in requests:
    req_int = ip_to_int(req_ip)
    best_prefix_len = -1
    verdict = "allow"

    for prefix_len, network, mask, action in compiled_rules:
      matches_subnet = (req_int & mask) == network
      is_higher_or_equal_priority = prefix_len >= best_prefix_len
      if matches_subnet and is_higher_or_equal_priority:
        best_prefix_len = prefix_len
        verdict = action

    outputs.append(verdict)

  return outputs
