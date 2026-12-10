import { slugifyFilePath } from "../node_modules/@quartz-community/utils/dist/path.js"
import fs from "fs"
const lines = fs.readFileSync(0, "utf8").split("\n").filter(Boolean)
console.log(JSON.stringify(Object.fromEntries(lines.map((l) => [l, slugifyFilePath(l)]))))
