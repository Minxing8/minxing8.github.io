#!/usr/bin/env bash
# Create a new piece of content from a template.
#
#   scripts/new.sh news    "Visiting ETH Zurich"
#   scripts/new.sh post    "Talk at ECCV 2027"        [YYYY-MM-DD]
#   scripts/new.sh blog    "Some thoughts on agents"  [YYYY-MM-DD]
#   scripts/new.sh project "My new project"
#
# The date defaults to today. The script prints the file it created and,
# for posts/blog/projects, the folder where the images go.
set -euo pipefail

usage() {
  sed -n '2,10p' "$0" | sed 's/^# \{0,1\}//'
  exit 1
}

[[ $# -lt 2 ]] && usage
kind="$1"
title="$2"
date="${3:-$(date +%Y-%m-%d)}"
year="${date:0:4}"

root="$(cd "$(dirname "$0")/.." && pwd)"
slug="$(echo "$title" | iconv -t ascii//TRANSLIT 2>/dev/null | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g; s/^-+|-+$//g')"
[[ -z "$slug" ]] && { echo "Could not make a file name from the title; use an English title."; exit 1; }
stem="$date-$slug"

case "$kind" in
  news)    template=news.md;    target="content/_news/$stem.md";      imgdir="" ;;
  post)    template=post.md;    target="content/_updates/$stem.md";   imgdir="assets/img/posts/$stem" ;;
  blog)    template=blog.md;    target="content/_posts/$stem.md";     imgdir="assets/img/blog/$stem" ;;
  project) template=project.md; target="content/_projects/$slug.md";  imgdir="assets/img/projects/$slug" ;;
  *) usage ;;
esac

cd "$root"
if [[ -e "$target" ]]; then
  echo "Already exists: $target"
  exit 1
fi

escaped_title="$(printf '%s' "$title" | sed 's/[&/\]/\\&/g')"
sed -e "s/__TITLE__/$escaped_title/g" \
    -e "s/__DATE__/$date/g" \
    -e "s/__YEAR__/$year/g" \
    -e "s/__SLUG__/$slug/g" \
    -e "s/__STEM__/$stem/g" \
    "templates/$template" > "$target"

echo "Created  $target"
if [[ -n "$imgdir" ]]; then
  mkdir -p "$imgdir"
  echo "Images   $imgdir/"
  echo "         (copy photos with: python3 scripts/add_images.py $imgdir <photos...>)"
fi
echo "Next     edit the file, then: git add -A && git commit -m \"Add $kind: $title\" && git push"
