#!/usr/bin/env ruby
# Structural validator for the Litigation module (the "does it parse" layer;
# tools/lint_vault.py is the "is the data right" layer).
#
# Checks:
#   1. every *.base file parses as YAML with a well-formed views array
#   2. every fenced ```base and ```meta-bind-button block in Case/ + Templates/
#      markdown parses; button templateFile/folderPath targets exist
#   3. literal frontmatter in Templates/*.md stays valid YAML (Templater
#      <% ... %> interpolations neutralized before parsing)
#   4. .obsidian JSON configs parse (types.json, community-plugins.json,
#      shipped plugin data.json files)
#   5. every ![[x.base#View]] embed anchor resolves to a real view name
#
# Usage:  ruby tools/validate_module.rb [vault-root]     (default: repo root)
# Exit 1 on any failure. Requires only the ruby shipped with macOS.

require "yaml"
require "json"
require "date"
Encoding.default_external = Encoding::UTF_8
Encoding.default_internal = Encoding::UTF_8

ROOT = File.expand_path(ARGV[0] || File.join(__dir__, ".."))
abort "usage: validate_module.rb <vault root> (#{ROOT} has no Case/)" unless Dir.exist?(File.join(ROOT, "Case"))
errors = []
ok = 0

def safe_yaml(text)
  YAML.safe_load(text, permitted_classes: [Date, Time])
end

def fenced_blocks(text, lang)
  blocks = []
  lines = text.lines
  i = 0
  while i < lines.length
    if lines[i] =~ /^([ >]*)```#{Regexp.escape(lang)}\s*$/
      indent = $1
      body = []
      i += 1
      while i < lines.length && lines[i] !~ /^#{Regexp.escape(indent)}```\s*$/
        body << lines[i].sub(/^#{Regexp.escape(indent)}/, "")
        i += 1
      end
      blocks << body.join
    end
    i += 1
  end
  blocks
end

base_views = {} # basename -> [view names]

# 1. .base files
Dir.glob(File.join(ROOT, "**", "*.base")).reject { |p| p.include?("/.obsidian/") }.each do |path|
  begin
    data = safe_yaml(File.read(path))
    raise "no views array" unless data.is_a?(Hash) && data["views"].is_a?(Array)
    raise "view missing type/name" if data["views"].any? { |v| !v["type"] || !v["name"] }
    base_views[File.basename(path)] = data["views"].map { |v| v["name"] }
    ok += 1
  rescue => e
    errors << "#{path}: #{e.message.lines.first&.strip}"
  end
end

# 2. embedded base + meta-bind-button blocks
Dir.glob(File.join(ROOT, "{Case,Templates}", "**", "*.md")).each do |path|
  text = File.read(path)
  fenced_blocks(text, "base").each_with_index do |block, i|
    begin
      data = safe_yaml(block)
      raise "no views" unless data.is_a?(Hash) && data["views"]
      ok += 1
    rescue => e
      errors << "#{path} [base ##{i + 1}]: #{e.message.lines.first&.strip}"
    end
  end
  fenced_blocks(text, "meta-bind-button").each_with_index do |block, i|
    begin
      data = safe_yaml(block)
      raise "missing label/action" unless data["label"] && (data["action"] || data["actions"])
      a = data["action"]
      if a && a["type"] == "templaterCreateNote"
        errors << "#{path} [button ##{i + 1}]: templateFile missing: #{a["templateFile"]}" unless File.exist?(File.join(ROOT, a["templateFile"]))
        errors << "#{path} [button ##{i + 1}]: folderPath missing: #{a["folderPath"]}" unless Dir.exist?(File.join(ROOT, a["folderPath"]))
      end
      ok += 1
    rescue => e
      errors << "#{path} [button ##{i + 1}]: #{e.message.lines.first&.strip}"
    end
  end
end

# 3. literal template frontmatter (skip tR-generated templates that start with <%*
#    and carry no frontmatter of their own)
Dir.glob(File.join(ROOT, "Templates", "*.md")).each do |path|
  text = File.read(path)
  body = text
  if text.start_with?("<%*")
    close = text.index("-%>\n")
    next if close.nil?
    body = text[(close + 4)..]
  end
  next unless body.lstrip.start_with?("---\n")
  fm = body.lstrip.sub(/\A---\n/, "").split(/^---\s*$/).first
  begin
    safe_yaml("---\n" + fm.gsub(/<%[^%]*%>/, "X"))
    ok += 1
  rescue => e
    errors << "#{path} [frontmatter]: #{e.message.lines.first&.strip}"
  end
end

# 4. JSON configs
configs = [".obsidian/types.json", ".obsidian/community-plugins.json", ".obsidian/app.json"] +
          Dir.glob(File.join(ROOT, ".obsidian", "plugins", "*", "data.json")).map { |p| p.sub("#{ROOT}/", "") }
configs.each do |rel|
  path = File.join(ROOT, rel)
  next unless File.exist?(path)
  begin
    JSON.parse(File.read(path))
    ok += 1
  rescue => e
    errors << "#{rel}: #{e.message.lines.first&.strip}"
  end
end

# 5. embed anchors resolve
Dir.glob(File.join(ROOT, "Case", "**", "*.md")).each do |path|
  File.read(path).scan(/!\[\[([^\]|#]+\.base)#([^\]|]+)\]\]/) do |base, view|
    names = base_views[File.basename(base)]
    if names.nil?
      errors << "#{path}: embed of unknown base #{base}"
    elsif !names.include?(view)
      errors << "#{path}: embed anchor '#{view}' not a view in #{base} (has: #{names.join(", ")})"
    else
      ok += 1
    end
  end
end

puts "checks passed: #{ok}"
if errors.empty?
  puts "ALL CLEAN"
else
  puts "ERRORS (#{errors.length}):"
  errors.each { |e| puts "  - #{e}" }
  exit 1
end
